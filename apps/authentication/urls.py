from django.urls import path

from .views import AuthenticationHomeView, CompanyRegisterView, ProfileSettingsView

urlpatterns = [
    path('', AuthenticationHomeView.as_view(), name='auth-home'),
    path('register-company/', CompanyRegisterView.as_view(), name='auth-register-company'),
    path('profile-settings/', ProfileSettingsView.as_view(), name='auth-profile-settings'),
]
