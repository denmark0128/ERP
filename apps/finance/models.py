from django.conf import settings
from django.db import models
from django.db.models import Q


class Account(models.Model):
	"""General ledger account."""

	class AccountType(models.TextChoices):
		ASSET = 'ASSET', 'Asset'
		LIABILITY = 'LIABILITY', 'Liability'
		EQUITY = 'EQUITY', 'Equity'
		REVENUE = 'REVENUE', 'Revenue'
		EXPENSE = 'EXPENSE', 'Expense'

	code = models.CharField(max_length=20, unique=True)
	name = models.CharField(max_length=255)
	account_type = models.CharField(max_length=20, choices=AccountType.choices)
	is_active = models.BooleanField(default=True)

	class Meta:
		ordering = ['code']

	def __str__(self) -> str:
		return f'{self.code} - {self.name}'


class JournalEntry(models.Model):
	"""Accounting journal header."""

	entry_number = models.CharField(max_length=40, unique=True)
	entry_date = models.DateField()
	description = models.CharField(max_length=255)
	posted_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['-entry_date', '-created_at']

	def __str__(self) -> str:
		return self.entry_number


class JournalLine(models.Model):
	"""Debit/credit line for a journal entry."""

	journal_entry = models.ForeignKey(JournalEntry, on_delete=models.CASCADE, related_name='lines')
	account = models.ForeignKey(Account, on_delete=models.PROTECT)
	debit = models.DecimalField(max_digits=14, decimal_places=2, default=0)
	credit = models.DecimalField(max_digits=14, decimal_places=2, default=0)
	memo = models.CharField(max_length=255, blank=True)

	class Meta:
		ordering = ['id']
		constraints = [
			models.CheckConstraint(
				condition=(Q(debit__gt=0, credit=0) | Q(credit__gt=0, debit=0)),
				name='journal_line_exactly_one_side',
			),
		]

	def __str__(self) -> str:
		return f'{self.journal_entry.entry_number} - {self.account.code}'

# Create your models here.
