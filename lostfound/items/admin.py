from django.contrib import admin
from .models import Item


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'kind', 'status', 'reporter', 'created_at')
    list_filter = ('kind', 'status', 'created_at')
    search_fields = ('title', 'description', 'location', 'reporter__username')
    actions = ['mark_verified', 'mark_resolved']

    def mark_verified(self, request, queryset):
        updated = queryset.update(status=Item.STATUS_VERIFIED)
        self.message_user(request, f"Marked {updated} item(s) as verified")

    mark_verified.short_description = 'Mark selected items as verified'

    def mark_resolved(self, request, queryset):
        updated = queryset.update(status=Item.STATUS_RESOLVED)
        self.message_user(request, f"Marked {updated} item(s) as resolved")

    mark_resolved.short_description = 'Mark selected items as resolved'
