from django import forms

from .models import Category, Product


class CategoryForm(forms.ModelForm):
    """Form for creating and updating product categories."""

    class Meta:
        model = Category
        fields = ['code', 'name', 'description', 'is_active']


class ProductForm(forms.ModelForm):
    """Form for creating and updating products."""

    class Meta:
        model = Product
        fields = [
            'sku',
            'name',
            'category',
            'description',
            'unit_of_measure',
            'cost_price',
            'selling_price',
            'is_active',
        ]
