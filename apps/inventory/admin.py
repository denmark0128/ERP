from django.contrib import admin

from .models import Category, Product, StockLedger, Warehouse


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
	list_display = ('code', 'name', 'is_active')
	list_filter = ('is_active',)
	search_fields = ('code', 'name')


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
	list_display = ('sku', 'name', 'unit_of_measure', 'cost_price', 'selling_price', 'is_active')
	list_filter = ('is_active',)
	search_fields = ('sku', 'name')


@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
	list_display = ('code', 'name', 'location', 'is_active')
	list_filter = ('is_active',)
	search_fields = ('code', 'name', 'location')


@admin.register(StockLedger)
class StockLedgerAdmin(admin.ModelAdmin):
	list_display = ('product', 'warehouse', 'movement_type', 'quantity', 'reference', 'created_at')
	list_filter = ('movement_type', 'warehouse', 'created_at')
	search_fields = ('product__sku', 'reference', 'notes')

# Register your models here.
