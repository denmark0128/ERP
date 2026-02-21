from django.urls import path

from .views import FinanceModuleStatusView

urlpatterns = [
    path('status/', FinanceModuleStatusView.as_view(), name='finance-module-status'),
]
