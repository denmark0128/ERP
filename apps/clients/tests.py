from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import Client, ClientContact


class ClientsModuleTests(TestCase):
	def setUp(self):
		self.user = get_user_model().objects.create_user(
			username='clients-user',
			email='clients-user@example.com',
			password='password123',
		)

	def test_clients_status_endpoint_authenticated(self):
		self.client.force_login(self.user)
		response = self.client.get('/api/v1/clients/status/')
		self.assertEqual(response.status_code, 200)
		self.assertEqual(response.json(), {'module': 'clients', 'status': 'ok'})

	def test_client_and_contact_string_values(self):
		client = Client.objects.create(code='C001', name='Globex LLC')
		contact = ClientContact.objects.create(client=client, full_name='Jane Contact', is_primary=True)

		self.assertEqual(str(client), 'C001 - Globex LLC')
		self.assertIn('Jane Contact', str(contact))
