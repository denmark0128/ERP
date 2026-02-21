"""Versioned API URL routing for ERP modules."""

from django.urls import include, path

urlpatterns = [
    path('auth/', include('apps.authentication.api_urls')),
    path('clients/', include('apps.clients.api_urls')),
    path('sales/', include('apps.sales.api_urls')),
    path('inventory/', include('apps.inventory.api_urls')),
    path('finance/', include('apps.finance.api_urls')),
    path('audit/', include('apps.audit.api_urls')),
    path('workforce/', include('apps.workforce.api_urls')),
]
