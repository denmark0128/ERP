from django.urls import path

from .views import ClientModuleStatusView

urlpatterns = [
    path('status/', ClientModuleStatusView.as_view(), name='clients-module-status'),
]
