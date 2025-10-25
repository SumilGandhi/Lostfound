from django.apps import AppConfig


class ItemsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'items'

    def ready(self):
        # import signals to connect handlers
        try:
            import items.signals  # noqa: F401
        except Exception:
            # Avoid breaking when running management commands during early development
            pass

        # Ensure 'Faculty' group exists and has permissions to change Item status after migrations
        try:
            from django.db.models.signals import post_migrate
            from django.dispatch import receiver

            from django.contrib.auth.models import Group, Permission

            @receiver(post_migrate)
            def create_faculty_group(sender, **kwargs):
                # Create a Faculty group and give it permission to change Item
                try:
                    group, created = Group.objects.get_or_create(name='Faculty')
                    # Attach model permissions for Item if available
                    perms = Permission.objects.filter(codename__in=['change_item', 'add_item', 'delete_item'])
                    for p in perms:
                        group.permissions.add(p)
                except Exception:
                    # During initial project setup or migrations this can fail; ignore safely
                    pass
        except Exception:
            pass
