from django.urls import path

from .views import FinanceHomeView, JournalEntryCreateView, JournalEntryDeleteView, JournalEntryListView, JournalEntryUpdateView

urlpatterns = [
    path('', FinanceHomeView.as_view(), name='finance-home'),
    path('journals/', JournalEntryListView.as_view(), name='finance-journals-list'),
    path('journals/create/', JournalEntryCreateView.as_view(), name='finance-journals-create'),
    path('journals/<int:pk>/edit/', JournalEntryUpdateView.as_view(), name='finance-journals-edit'),
    path('journals/<int:pk>/delete/', JournalEntryDeleteView.as_view(), name='finance-journals-delete'),
]
