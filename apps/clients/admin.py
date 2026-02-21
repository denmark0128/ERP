from django.contrib import admin

from .models import Client, ClientContact


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
	list_display = ('code', 'name', 'email', 'phone', 'credit_limit', 'is_active')
	list_filter = ('is_active',)
	search_fields = ('code', 'name', 'email')


@admin.register(ClientContact)
class ClientContactAdmin(admin.ModelAdmin):
	list_display = ('full_name', 'client', 'email', 'phone', 'is_primary')
	list_filter = ('is_primary',)
	search_fields = ('full_name', 'email', 'client__name', 'client__code')

# Register your models here.
