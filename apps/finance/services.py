"""Finance module application services."""

from decimal import Decimal

from django.core.exceptions import ValidationError
from django.db import transaction

from apps.audit.services import AuditService

from .models import JournalEntry, JournalLine


class JournalService:
    """Use-cases for posting journal entries with accounting validation."""

    @staticmethod
    @transaction.atomic
    def post_entry(*, entry_number: str, entry_date, description: str, lines: list[dict], posted_by=None) -> JournalEntry:
        if not lines:
            raise ValidationError('At least one journal line is required.')

        total_debit = sum(Decimal(str(line.get('debit', 0))) for line in lines)
        total_credit = sum(Decimal(str(line.get('credit', 0))) for line in lines)
        if total_debit != total_credit:
            raise ValidationError('Journal entry is not balanced.')

        entry = JournalEntry.objects.create(
            entry_number=entry_number,
            entry_date=entry_date,
            description=description,
            posted_by=posted_by,
        )

        for line in lines:
            JournalLine.objects.create(
                journal_entry=entry,
                account=line['account'],
                debit=Decimal(str(line.get('debit', 0))),
                credit=Decimal(str(line.get('credit', 0))),
                memo=line.get('memo', ''),
            )

        AuditService.log_event(
            module='finance',
            action='post_journal_entry',
            entity_type='JournalEntry',
            entity_id=str(entry.id),
            actor=posted_by,
            payload={
                'entry_number': entry.entry_number,
                'total_debit': str(total_debit),
                'total_credit': str(total_credit),
            },
        )
        return entry
