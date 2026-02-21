from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, TemplateView, UpdateView

from .forms import JournalEntryForm
from apps.finance.models import Account, JournalEntry, JournalLine
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView


class FinanceModuleStatusView(APIView):
    """Simple operational status endpoint for finance module."""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({'module': 'finance', 'status': 'ok'})


class FinanceHomeView(TemplateView):
	"""Web entry page for finance and reporting module."""

	template_name = 'finance/index.html'

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context.update(
			{
				'account_count': Account.objects.count(),
				'journal_count': JournalEntry.objects.count(),
				'journal_line_count': JournalLine.objects.count(),
				'recent_accounts': Account.objects.order_by('code')[:10],
				'recent_journals': JournalEntry.objects.select_related('posted_by').order_by('-created_at')[:10],
			}
		)
		return context


class JournalEntryListView(ListView):
	"""List view for journal entry headers."""

	template_name = 'finance/journal_list.html'
	model = JournalEntry
	context_object_name = 'journals'
	paginate_by = 20


class JournalEntryCreateView(CreateView):
	"""Create view for journal entries."""

	template_name = 'finance/journal_form.html'
	model = JournalEntry
	form_class = JournalEntryForm
	success_url = reverse_lazy('finance-journals-list')

	def form_valid(self, form):
		if self.request.user.is_authenticated:
			form.instance.posted_by = self.request.user
		return super().form_valid(form)


class JournalEntryUpdateView(UpdateView):
	"""Update view for journal entries."""

	template_name = 'finance/journal_form.html'
	model = JournalEntry
	form_class = JournalEntryForm
	success_url = reverse_lazy('finance-journals-list')


class JournalEntryDeleteView(DeleteView):
	"""Delete view for journal entries."""

	template_name = 'finance/journal_confirm_delete.html'
	model = JournalEntry
	success_url = reverse_lazy('finance-journals-list')

# Create your views here.
