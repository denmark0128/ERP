from django import forms

from .models import SalesOrder


class SalesOrderForm(forms.ModelForm):
    """Form for creating and updating sales orders."""

    class Meta:
        model = SalesOrder
        fields = ['order_number', 'client', 'status', 'order_date', 'due_date', 'total_amount']
        widgets = {
            'order_date': forms.DateInput(attrs={'type': 'date'}),
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }
