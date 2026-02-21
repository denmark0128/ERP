from django.contrib import admin

from .models import Account, JournalEntry, JournalLine


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
	list_display = ('code', 'name', 'account_type', 'is_active')
	list_filter = ('account_type', 'is_active')
	search_fields = ('code', 'name')


class JournalLineInline(admin.TabularInline):
	model = JournalLine
	extra = 0


@admin.register(JournalEntry)
class JournalEntryAdmin(admin.ModelAdmin):
	list_display = ('entry_number', 'entry_date', 'description', 'posted_by', 'created_at')
	list_filter = ('entry_date',)
	search_fields = ('entry_number', 'description')
	inlines = [JournalLineInline]

# Register your models here.
