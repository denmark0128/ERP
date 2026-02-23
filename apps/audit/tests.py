from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import AuditEvent


class AuditModuleTests(TestCase):
	def setUp(self):
		self.user = get_user_model().objects.create_user(
			username='audit-user',
			email='audit-user@example.com',
			password='password123',
		)

	def test_audit_status_endpoint_authenticated(self):
		self.client.force_login(self.user)
		response = self.client.get('/api/v1/audit/status/')
		self.assertEqual(response.status_code, 200)
		self.assertEqual(response.json(), {'module': 'audit', 'status': 'ok'})

	def test_audit_event_string_value(self):
		event = AuditEvent.objects.create(
			module='workforce',
			action='create_payroll',
			entity_type='Payroll',
			entity_id='1',
			actor=self.user,
		)
		self.assertIn('workforce:create_payroll:Payroll:1', str(event))
