from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import Company, UserProfile


class AuthenticationModuleTests(TestCase):
	def setUp(self):
		self.user_model = get_user_model()
		self.user = self.user_model.objects.create_user(
			username='auth-user',
			email='auth-user@example.com',
			password='password123',
		)

	def test_auth_status_endpoint_requires_authenticated_user(self):
		response = self.client.get('/api/v1/auth/status/')
		self.assertIn(response.status_code, [401, 403])

	def test_auth_status_endpoint_returns_ok_for_authenticated_user(self):
		self.client.force_login(self.user)
		response = self.client.get('/api/v1/auth/status/')
		self.assertEqual(response.status_code, 200)
		self.assertEqual(response.json(), {'module': 'authentication', 'status': 'ok'})

	def test_company_and_user_profile_string_values(self):
		company = Company.objects.create(name='Acme Corporation', code='ACME')
		profile = UserProfile.objects.create(user=self.user, company=company, role=UserProfile.Role.OWNER)

		self.assertIn('ACME', str(company))
		self.assertIn(self.user.username, str(profile))
