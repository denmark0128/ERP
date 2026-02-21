from django import forms

from .models import Client


class ClientForm(forms.ModelForm):
    """Form for creating and updating client records."""

    class Meta:
        model = Client
        fields = ['code', 'name', 'email', 'phone', 'credit_limit', 'is_active']
