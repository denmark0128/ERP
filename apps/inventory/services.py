"""Inventory module application services."""

from decimal import Decimal

from django.db import transaction
from django.db.models import Sum

from apps.audit.services import AuditService

from .models import StockLedger


class InventoryService:
    """Use-cases for inventory movement and stock evaluation."""

    @staticmethod
    @transaction.atomic
    def record_movement(
        *,
        product,
        warehouse,
        movement_type: str,
        quantity: Decimal,
        reference: str,
        notes: str = '',
        performed_by=None,
    ) -> StockLedger:
        entry = StockLedger.objects.create(
            product=product,
            warehouse=warehouse,
            movement_type=movement_type,
            quantity=quantity,
            reference=reference,
            notes=notes,
            performed_by=performed_by,
        )
        AuditService.log_event(
            module='inventory',
            action='record_movement',
            entity_type='StockLedger',
            entity_id=str(entry.id),
            actor=performed_by,
            payload={
                'product': product.sku,
                'warehouse': warehouse.code,
                'movement_type': movement_type,
                'quantity': str(quantity),
            },
        )
        return entry

    @staticmethod
    def get_on_hand(*, product, warehouse) -> Decimal:
        inbound = (
            StockLedger.objects.filter(
                product=product,
                warehouse=warehouse,
                movement_type=StockLedger.MovementType.INBOUND,
            ).aggregate(total=Sum('quantity'))['total']
            or Decimal('0')
        )
        outbound = (
            StockLedger.objects.filter(
                product=product,
                warehouse=warehouse,
                movement_type=StockLedger.MovementType.OUTBOUND,
            ).aggregate(total=Sum('quantity'))['total']
            or Decimal('0')
        )
        adjustments = (
            StockLedger.objects.filter(
                product=product,
                warehouse=warehouse,
                movement_type=StockLedger.MovementType.ADJUSTMENT,
            ).aggregate(total=Sum('quantity'))['total']
            or Decimal('0')
        )
        return inbound - outbound + adjustments
