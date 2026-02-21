from django.conf import settings
from django.db import models


class AuditEvent(models.Model):
	"""Immutable operational event log for compliance and traceability."""

	module = models.CharField(max_length=50)
	action = models.CharField(max_length=100)
	entity_type = models.CharField(max_length=100)
	entity_id = models.CharField(max_length=100)
	actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
	payload = models.JSONField(default=dict, blank=True)
	ip_address = models.GenericIPAddressField(null=True, blank=True)
	request_id = models.CharField(max_length=100, blank=True)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['-created_at']
		indexes = [
			models.Index(fields=['module', 'action']),
			models.Index(fields=['entity_type', 'entity_id']),
			models.Index(fields=['created_at']),
		]

	def __str__(self) -> str:
		return f'{self.module}:{self.action}:{self.entity_type}:{self.entity_id}'

# Create your models here.
