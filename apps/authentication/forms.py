from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Company, User, UserProfile


class CompanyRegistrationForm(UserCreationForm):
    """Register a new company and its initial owner account."""

    company_name = forms.CharField(max_length=255)
    company_code = forms.CharField(max_length=30)
    company_email = forms.EmailField(required=False)
    company_phone = forms.CharField(max_length=30, required=False)
    company_address = forms.CharField(max_length=255, required=False)
    company_city = forms.CharField(max_length=100, required=False)
    company_region = forms.CharField(max_length=100, required=False)
    company_logo = forms.ImageField(required=False)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']

    def clean_company_code(self):
        code = self.cleaned_data['company_code'].strip().upper()
        if Company.objects.filter(code=code).exists():
            raise forms.ValidationError('Company code already exists.')
        return code


class CompanyProfileForm(forms.ModelForm):
    """Edit company profile information and logo."""

    class Meta:
        model = Company
        fields = ['name', 'code', 'email', 'phone', 'address', 'city', 'region', 'logo']


class UserProfileForm(forms.ModelForm):
    """Edit user avatar metadata."""

    class Meta:
        model = UserProfile
        fields = ['avatar']


class UserAccountForm(forms.ModelForm):
    """Edit primary user account identity fields."""

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']
