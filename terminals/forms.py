from django import forms
from accounts.forms import StyledFormMixin
from .models import Terminal

class TerminalForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Terminal
        fields = ['name', 'city', 'address', 'contact_number', 'manager_name', 'google_maps_url', 'status']
        widgets = {'address': forms.Textarea(attrs={'rows': 2})}
