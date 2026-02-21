from django.urls import path

from .views import WorkforceModuleStatusView

urlpatterns = [
    path('status/', WorkforceModuleStatusView.as_view(), name='workforce-module-status'),
]
