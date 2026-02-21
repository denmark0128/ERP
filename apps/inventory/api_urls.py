from django.urls import path

from .views import InventoryModuleStatusView

urlpatterns = [
    path('status/', InventoryModuleStatusView.as_view(), name='inventory-module-status'),
]
