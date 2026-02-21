from django.urls import path

from .views import AuthModuleStatusView

urlpatterns = [
    path('status/', AuthModuleStatusView.as_view(), name='auth-module-status'),
]
