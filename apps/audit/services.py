"""Audit module services."""

from typing import Any

from .models import AuditEvent


class AuditService:
    """Application service responsible for recording immutable audit events."""

    @staticmethod
    def log_event(
        *,
        module: str,
        action: str,
        entity_type: str,
        entity_id: str,
        actor=None,
        payload: dict[str, Any] | None = None,
        ip_address: str | None = None,
        request_id: str | None = None,
    ) -> AuditEvent:
        return AuditEvent.objects.create(
            module=module,
            action=action,
            entity_type=entity_type,
            entity_id=entity_id,
            actor=actor,
            payload=payload or {},
            ip_address=ip_address,
            request_id=request_id or '',
        )
