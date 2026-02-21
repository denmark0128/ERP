"""Web URL routing for Django template pages."""

from django.urls import include, path

from .views import DashboardView

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('authentication/', include('apps.authentication.urls')),
    path('clients/', include('apps.clients.urls')),
    path('sales/', include('apps.sales.urls')),
    path('inventory/', include('apps.inventory.urls')),
    path('finance/', include('apps.finance.urls')),
    path('audit/', include('apps.audit.urls')),
    path('workforce/', include('apps.workforce.urls')),
]
