from django.urls import path

from .views import AuditModuleStatusView

urlpatterns = [
    path('status/', AuditModuleStatusView.as_view(), name='audit-module-status'),
]
