from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase

from .models import Category, Product, StockLedger, Warehouse


class InventoryModuleTests(TestCase):
	def setUp(self):
		self.user = get_user_model().objects.create_user(
			username='inventory-user',
			email='inventory-user@example.com',
			password='password123',
		)

	def test_inventory_status_endpoint_authenticated(self):
		self.client.force_login(self.user)
		response = self.client.get('/api/v1/inventory/status/')
		self.assertEqual(response.status_code, 200)
		self.assertEqual(response.json(), {'module': 'inventory', 'status': 'ok'})

	def test_stock_ledger_quantity_must_be_positive(self):
		category = Category.objects.create(code='CAT-01', name='Category 01')
		product = Product.objects.create(sku='INV-001', name='Inventory Item', category=category)
		warehouse = Warehouse.objects.create(code='WH-01', name='Main Warehouse')

		ledger = StockLedger(
			product=product,
			warehouse=warehouse,
			movement_type=StockLedger.MovementType.INBOUND,
			quantity=Decimal('0'),
			reference='TEST',
			performed_by=self.user,
		)

		with self.assertRaises(ValidationError):
			ledger.full_clean()
