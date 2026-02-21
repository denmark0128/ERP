from django.contrib import admin

from .models import AuditEvent


@admin.register(AuditEvent)
class AuditEventAdmin(admin.ModelAdmin):
	list_display = ('module', 'action', 'entity_type', 'entity_id', 'actor', 'created_at')
	list_filter = ('module', 'action', 'created_at')
	search_fields = ('entity_type', 'entity_id', 'request_id')

# Register your models here.
