from django.contrib import admin

from .models import SalesOrder, SalesOrderLine


class SalesOrderLineInline(admin.TabularInline):
	model = SalesOrderLine
	extra = 0


@admin.register(SalesOrder)
class SalesOrderAdmin(admin.ModelAdmin):
	list_display = ('order_number', 'client', 'status', 'order_date', 'due_date', 'total_amount')
	list_filter = ('status', 'order_date')
	search_fields = ('order_number', 'client__name', 'client__code')
	inlines = [SalesOrderLineInline]

# Register your models here.
