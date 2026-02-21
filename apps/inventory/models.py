from django.conf import settings
from django.db import models
from django.db.models import Q


class Category(models.Model):
	"""Product category for inventory classification."""

	code = models.CharField(max_length=30, unique=True)
	name = models.CharField(max_length=120)
	description = models.CharField(max_length=255, blank=True)
	is_active = models.BooleanField(default=True)

	class Meta:
		ordering = ['code']

	def __str__(self) -> str:
		return f'{self.code} - {self.name}'


class Product(models.Model):
	"""Catalog item that can be sold and stocked."""

	sku = models.CharField(max_length=60, unique=True)
	name = models.CharField(max_length=255)
	category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='products', null=True, blank=True)
	description = models.TextField(blank=True)
	unit_of_measure = models.CharField(max_length=20, default='EA')
	cost_price = models.DecimalField(max_digits=14, decimal_places=2, default=0)
	selling_price = models.DecimalField(max_digits=14, decimal_places=2, default=0)
	is_active = models.BooleanField(default=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ['sku']

	def __str__(self) -> str:
		return f'{self.sku} - {self.name}'


class Warehouse(models.Model):
	"""Physical or virtual location for stock keeping."""

	code = models.CharField(max_length=20, unique=True)
	name = models.CharField(max_length=255)
	location = models.CharField(max_length=255, blank=True)
	is_active = models.BooleanField(default=True)

	class Meta:
		ordering = ['code']

	def __str__(self) -> str:
		return f'{self.code} - {self.name}'


class StockLedger(models.Model):
	"""Append-only stock movement ledger for traceable inventory changes."""

	class MovementType(models.TextChoices):
		INBOUND = 'IN', 'Inbound'
		OUTBOUND = 'OUT', 'Outbound'
		ADJUSTMENT = 'ADJ', 'Adjustment'

	product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='ledger_entries')
	warehouse = models.ForeignKey(Warehouse, on_delete=models.PROTECT, related_name='ledger_entries')
	movement_type = models.CharField(max_length=5, choices=MovementType.choices)
	quantity = models.DecimalField(max_digits=14, decimal_places=3)
	reference = models.CharField(max_length=100)
	notes = models.CharField(max_length=255, blank=True)
	performed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['-created_at']
		constraints = [
			models.CheckConstraint(condition=Q(quantity__gt=0), name='stock_ledger_quantity_positive'),
		]

	def __str__(self) -> str:
		return f'{self.product.sku} {self.movement_type} {self.quantity}'

# Create your models here.
