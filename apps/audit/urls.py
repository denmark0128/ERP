from django.urls import path

from .views import AuditHomeView

urlpatterns = [
    path('', AuditHomeView.as_view(), name='audit-home'),
]
