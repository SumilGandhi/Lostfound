from django.test import TestCase, override_settings
from django.contrib.auth import get_user_model
from django.core import mail

from .models import Item


User = get_user_model()


class NotificationTests(TestCase):

    @override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
    def test_notify_reporter_when_match_created(self):
        # Create a reporter user with email
        reporter = User.objects.create_user(username='r1', email='r1@example.com', password='pass')
        # Existing lost item (open)
        lost = Item.objects.create(
            title='Blue Umbrella',
            description='Blue umbrella with wooden handle',
            location='Library',
            kind='lost',
            reporter=reporter,
        )

        # Post a new found item that should match (title contains 'Blue')
        finder = User.objects.create_user(username='f1', email='f1@example.com', password='pass')
        found = Item.objects.create(
            title='Blue Umbrella found',
            description='Found near library',
            location='Library',
            kind='found',
            reporter=finder,
        )

        # An email should be queued to the lost.reporter
        self.assertEqual(len(mail.outbox), 1)
        sent = mail.outbox[0]
        self.assertIn('Possible match', sent.subject)
        self.assertIn('r1@example.com', sent.to)

    @override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
    def test_notify_reporter_when_resolved(self):
        reporter = User.objects.create_user(username='r2', email='r2@example.com', password='pass')
        lost = Item.objects.create(
            title='Red Scarf',
            kind='lost',
            reporter=reporter,
        )

        # Simulate a staff user marking it resolved
        staff = User.objects.create_user(username='s1', email='s1@example.com', password='pass', is_staff=True)
        lost.status = Item.STATUS_RESOLVED
        lost.resolved_by = staff
        lost.save()

        self.assertEqual(len(mail.outbox), 1)
        sent = mail.outbox[0]
        self.assertIn('marked resolved', sent.subject.lower())
        self.assertIn('r2@example.com', sent.to)


class PermissionTests(TestCase):
    def setUp(self):
        from django.contrib.auth.models import Group
        self.User = User
        # Create users
        self.normal = self.User.objects.create_user(username='normal', password='pass')
        self.faculty = self.User.objects.create_user(username='faculty', password='pass')
        # Ensure Faculty group exists and add faculty user
        Group.objects.get_or_create(name='Faculty')
        grp = Group.objects.get(name='Faculty')
        grp.user_set.add(self.faculty)

    def test_faculty_can_verify(self):
        # Create an item
        item = Item.objects.create(title='Test', kind='lost', reporter=self.normal)
        self.client.login(username='faculty', password='pass')
        # Post verify
        resp = self.client.post(f"/item/{item.pk}/verify/")
        # reload
        item.refresh_from_db()
        self.assertEqual(item.status, Item.STATUS_VERIFIED)

    def test_normal_cannot_verify(self):
        item = Item.objects.create(title='Test2', kind='found', reporter=self.normal)
        self.client.login(username='normal', password='pass')
        resp = self.client.post(f"/item/{item.pk}/verify/")
        item.refresh_from_db()
        # status should remain open
        self.assertEqual(item.status, Item.STATUS_OPEN)
