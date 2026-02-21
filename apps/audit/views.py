from django.views.generic import TemplateView
from apps.audit.models import AuditEvent
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView


class AuditModuleStatusView(APIView):
	"""Simple operational status endpoint for audit module."""

	permission_classes = [IsAuthenticated]

	def get(self, request):
		return Response({'module': 'audit', 'status': 'ok'})


class AuditHomeView(TemplateView):
	"""Web entry page for audit log module."""

	template_name = 'audit/index.html'

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context.update(
			{
				'audit_count': AuditEvent.objects.count(),
				'recent_events': AuditEvent.objects.select_related('actor').order_by('-created_at')[:25],
			}
		)
		return context

# Create your views here.
