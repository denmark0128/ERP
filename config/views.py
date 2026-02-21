"""Web views for top-level ERP pages."""

from apps.audit.models import AuditEvent
from apps.authentication.models import User
from apps.clients.models import Client
from apps.finance.models import JournalEntry
from apps.inventory.models import Product
from apps.sales.models import SalesOrder
from apps.workforce.models import Employee, Payroll
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView


class DashboardView(LoginRequiredMixin, TemplateView):
    """Primary dashboard landing page for ERP web UI."""

    template_name = 'dashboard.html'
    login_url = '/accounts/login/'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'kpi_users': User.objects.count(),
                'kpi_clients': Client.objects.count(),
                'kpi_orders': SalesOrder.objects.count(),
                'kpi_products': Product.objects.count(),
                'kpi_journals': JournalEntry.objects.count(),
                'kpi_audits': AuditEvent.objects.count(),
                'kpi_employees': Employee.objects.count(),
                'kpi_payrolls': Payroll.objects.count(),
                'recent_orders': SalesOrder.objects.select_related('client').order_by('-created_at')[:5],
                'recent_audits': AuditEvent.objects.select_related('actor').order_by('-created_at')[:5],
            }
        )
        return context
