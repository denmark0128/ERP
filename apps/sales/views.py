from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, TemplateView, UpdateView

from .forms import SalesOrderForm
from apps.sales.models import SalesOrder, SalesOrderLine
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView


class SalesModuleStatusView(APIView):
    """Simple operational status endpoint for sales module."""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({'module': 'sales', 'status': 'ok'})


class SalesHomeView(TemplateView):
	"""Web entry page for sales and transactions module."""

	template_name = 'sales/index.html'

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context.update(
			{
				'order_count': SalesOrder.objects.count(),
				'draft_order_count': SalesOrder.objects.filter(status=SalesOrder.Status.DRAFT).count(),
				'confirmed_order_count': SalesOrder.objects.filter(status=SalesOrder.Status.CONFIRMED).count(),
				'line_count': SalesOrderLine.objects.count(),
				'recent_orders': SalesOrder.objects.select_related('client').order_by('-created_at')[:10],
				'recent_lines': SalesOrderLine.objects.select_related('order', 'product').order_by('-id')[:10],
			}
		)
		return context


class SalesOrderListView(ListView):
	"""List view for sales order headers."""

	template_name = 'sales/order_list.html'
	model = SalesOrder
	context_object_name = 'orders'
	paginate_by = 20


class SalesOrderCreateView(CreateView):
	"""Create view for sales orders."""

	template_name = 'sales/order_form.html'
	model = SalesOrder
	form_class = SalesOrderForm
	success_url = reverse_lazy('sales-orders-list')

	def form_valid(self, form):
		if self.request.user.is_authenticated:
			form.instance.created_by = self.request.user
		return super().form_valid(form)


class SalesOrderUpdateView(UpdateView):
	"""Update view for sales orders."""

	template_name = 'sales/order_form.html'
	model = SalesOrder
	form_class = SalesOrderForm
	success_url = reverse_lazy('sales-orders-list')


class SalesOrderDeleteView(DeleteView):
	"""Delete view for sales orders."""

	template_name = 'sales/order_confirm_delete.html'
	model = SalesOrder
	success_url = reverse_lazy('sales-orders-list')

# Create your views here.
