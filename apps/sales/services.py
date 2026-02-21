"""Sales module application services."""

from decimal import Decimal

from django.db import transaction

from apps.audit.services import AuditService

from .models import SalesOrder, SalesOrderLine


class SalesOrderService:
    """Use-cases for sales order operations."""

    @staticmethod
    @transaction.atomic
    def create_order(*, client, order_number: str, order_date, lines: list[dict], created_by=None) -> SalesOrder:
        order = SalesOrder.objects.create(
            order_number=order_number,
            client=client,
            order_date=order_date,
            created_by=created_by,
        )

        running_total = Decimal('0')
        for line in lines:
            quantity = Decimal(str(line['quantity']))
            unit_price = Decimal(str(line['unit_price']))
            line_total = quantity * unit_price
            running_total += line_total
            SalesOrderLine.objects.create(
                order=order,
                product=line['product'],
                quantity=quantity,
                unit_price=unit_price,
                line_total=line_total,
            )

        order.total_amount = running_total
        order.save(update_fields=['total_amount'])

        AuditService.log_event(
            module='sales',
            action='create_order',
            entity_type='SalesOrder',
            entity_id=str(order.id),
            actor=created_by,
            payload={'order_number': order.order_number, 'total_amount': str(order.total_amount)},
        )
        return order
