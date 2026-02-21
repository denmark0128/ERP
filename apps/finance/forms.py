from django import forms

from .models import JournalEntry


class JournalEntryForm(forms.ModelForm):
    """Form for creating and updating journal entry headers."""

    class Meta:
        model = JournalEntry
        fields = ['entry_number', 'entry_date', 'description']
        widgets = {
            'entry_date': forms.DateInput(attrs={'type': 'date'}),
        }
