from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, TemplateView, UpdateView

from .forms import ClientForm
from apps.clients.models import Client, ClientContact
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView


class ClientModuleStatusView(APIView):
	"""Simple operational status endpoint for client module."""

	permission_classes = [IsAuthenticated]

	def get(self, request):
		return Response({'module': 'clients', 'status': 'ok'})


class ClientsHomeView(TemplateView):
	"""Web entry page for client management module."""

	template_name = 'clients/index.html'

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context.update(
			{
				'client_count': Client.objects.count(),
				'active_client_count': Client.objects.filter(is_active=True).count(),
				'contact_count': ClientContact.objects.count(),
				'recent_clients': Client.objects.order_by('-created_at')[:10],
				'recent_contacts': ClientContact.objects.select_related('client').order_by('-created_at')[:10],
			}
		)
		return context


class ClientListView(ListView):
	"""List view for client records."""

	template_name = 'clients/client_list.html'
	model = Client
	context_object_name = 'clients'
	paginate_by = 20


class ClientCreateView(CreateView):
	"""Create view for client records."""

	template_name = 'clients/client_form.html'
	model = Client
	form_class = ClientForm
	success_url = reverse_lazy('clients-list')


class ClientUpdateView(UpdateView):
	"""Update view for client records."""

	template_name = 'clients/client_form.html'
	model = Client
	form_class = ClientForm
	success_url = reverse_lazy('clients-list')


class ClientDeleteView(DeleteView):
	"""Delete view for client records."""

	template_name = 'clients/client_confirm_delete.html'
	model = Client
	success_url = reverse_lazy('clients-list')

# Create your views here.
