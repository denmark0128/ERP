from django.conf import settings
from django.db import models


class SalesOrder(models.Model):
	"""Sales transaction header for order lifecycle management."""

	class Status(models.TextChoices):
		DRAFT = 'DRAFT', 'Draft'
		CONFIRMED = 'CONFIRMED', 'Confirmed'
		COMPLETED = 'COMPLETED', 'Completed'
		CANCELLED = 'CANCELLED', 'Cancelled'

	order_number = models.CharField(max_length=40, unique=True)
	client = models.ForeignKey('clients.Client', on_delete=models.PROTECT, related_name='sales_orders')
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.DRAFT)
	order_date = models.DateField()
	due_date = models.DateField(null=True, blank=True)
	total_amount = models.DecimalField(max_digits=14, decimal_places=2, default=0)
	created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ['-order_date', '-created_at']

	def __str__(self) -> str:
		return self.order_number


class SalesOrderLine(models.Model):
	"""Line item for a sales order."""

	order = models.ForeignKey(SalesOrder, on_delete=models.CASCADE, related_name='lines')
	product = models.ForeignKey('inventory.Product', on_delete=models.PROTECT)
	quantity = models.DecimalField(max_digits=14, decimal_places=3)
	unit_price = models.DecimalField(max_digits=14, decimal_places=2)
	line_total = models.DecimalField(max_digits=14, decimal_places=2)

	class Meta:
		ordering = ['id']

	def __str__(self) -> str:
		return f'{self.order.order_number} - {self.product.sku}'

# Create your models here.
