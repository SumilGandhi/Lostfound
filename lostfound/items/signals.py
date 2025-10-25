from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings

from .models import Item


def _find_matches(item):
    """Return queryset of matching opposite-kind open items.

    Matching strategy (simple): case-insensitive containment on title or location.
    """
    opposite_kind = 'found' if item.kind == 'lost' else 'lost'
    qs = Item.objects.filter(kind=opposite_kind, status=Item.STATUS_OPEN)
    title = item.title or ''
    location = item.location or ''
    if title:
        qs = qs.filter(title__icontains=title.split()[0])
    if location:
        qs = qs.filter(location__icontains=location)
    return qs


@receiver(post_save, sender=Item)
def notify_on_create_or_status_change(sender, instance, created, **kwargs):
    # When a new item is created, notify reporters of matching opposite items
    if created:
        matches = _find_matches(instance)
        subject = f"Possible match for your report: {instance.title}"
        message = (
            f"A new {instance.get_kind_display()} item was reported that may match your report.\n\n"
            f"Title: {instance.title}\nLocation: {instance.location}\nDate: {instance.date_event}\n\n"
            f"Please check the app for details:"
        )
        recipients = set(m.reporter.email for m in matches if m.reporter and m.reporter.email)
        if recipients:
            send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, list(recipients))

    # When status becomes resolved, notify the original reporter
    if not created and instance.status == Item.STATUS_RESOLVED:
        reporter = instance.reporter
        if reporter and reporter.email:
            subject = f"Your report was marked resolved: {instance.title}"
            message = (
                f"Your reported item '{instance.title}' was marked as resolved by staff.\n\n"
                f"If this is incorrect please contact administration.\n"
            )
            send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [reporter.email])
