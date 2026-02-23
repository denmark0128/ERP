from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone

from apps.audit.models import AuditEvent
from apps.clients.models import Client
from apps.inventory.models import Product

from .models import SalesOrder, SalesOrderLine
from .services import SalesOrderService


class SalesModuleTests(TestCase):
	def setUp(self):
		self.user = get_user_model().objects.create_user(
			username='sales-user',
			email='sales-user@example.com',
			password='password123',
		)
		self.client_obj = Client.objects.create(code='CL-SALES', name='Sales Client')
		self.product = Product.objects.create(sku='SKU-001', name='Item 1', selling_price=Decimal('15.00'))

	def test_sales_status_endpoint_authenticated(self):
		self.client.force_login(self.user)
		response = self.client.get('/api/v1/sales/status/')
		self.assertEqual(response.status_code, 200)
		self.assertEqual(response.json(), {'module': 'sales', 'status': 'ok'})

	def test_sales_order_service_creates_lines_total_and_audit_event(self):
		order = SalesOrderService.create_order(
			client=self.client_obj,
			order_number='SO-1001',
			order_date=timezone.localdate(),
			lines=[
				{'product': self.product, 'quantity': Decimal('2'), 'unit_price': Decimal('10.00')},
				{'product': self.product, 'quantity': Decimal('1'), 'unit_price': Decimal('5.50')},
			],
			created_by=self.user,
		)

		self.assertEqual(order.total_amount, Decimal('25.50'))
		self.assertEqual(SalesOrder.objects.count(), 1)
		self.assertEqual(SalesOrderLine.objects.count(), 2)
		self.assertTrue(AuditEvent.objects.filter(module='sales', action='create_order').exists())
