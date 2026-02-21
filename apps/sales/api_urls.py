from django.urls import path

from .views import SalesModuleStatusView

urlpatterns = [
    path('status/', SalesModuleStatusView.as_view(), name='sales-module-status'),
]
