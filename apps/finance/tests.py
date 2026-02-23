from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from apps.audit.models import AuditEvent

from .models import Account, JournalEntry, JournalLine
from .services import JournalService


class FinanceModuleTests(TestCase):
	def setUp(self):
		self.user = get_user_model().objects.create_user(
			username='finance-user',
			email='finance-user@example.com',
			password='password123',
		)
		self.cash = Account.objects.create(code='1000', name='Cash', account_type=Account.AccountType.ASSET)
		self.revenue = Account.objects.create(code='4000', name='Revenue', account_type=Account.AccountType.REVENUE)

	def test_finance_status_endpoint_authenticated(self):
		self.client.force_login(self.user)
		response = self.client.get('/api/v1/finance/status/')
		self.assertEqual(response.status_code, 200)
		self.assertEqual(response.json(), {'module': 'finance', 'status': 'ok'})

	def test_journal_service_rejects_unbalanced_lines(self):
		with self.assertRaises(ValidationError):
			JournalService.post_entry(
				entry_number='JE-UNBAL-1',
				entry_date=timezone.localdate(),
				description='Unbalanced test',
				lines=[
					{'account': self.cash, 'debit': Decimal('100.00'), 'credit': Decimal('0')},
					{'account': self.revenue, 'debit': Decimal('0'), 'credit': Decimal('90.00')},
				],
				posted_by=self.user,
			)

	def test_journal_service_posts_balanced_entry_and_logs_audit(self):
		entry = JournalService.post_entry(
			entry_number='JE-0001',
			entry_date=timezone.localdate(),
			description='Balanced test',
			lines=[
				{'account': self.cash, 'debit': Decimal('100.00'), 'credit': Decimal('0')},
				{'account': self.revenue, 'debit': Decimal('0'), 'credit': Decimal('100.00')},
			],
			posted_by=self.user,
		)

		self.assertEqual(JournalEntry.objects.count(), 1)
		self.assertEqual(JournalLine.objects.filter(journal_entry=entry).count(), 2)
		self.assertTrue(AuditEvent.objects.filter(module='finance', action='post_journal_entry').exists())
