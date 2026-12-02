from django import forms
from accounts.forms import StyledFormMixin
from .models import BusCompany

class BusCompanyForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = BusCompany
        fields = ['name', 'logo', 'registration_number', 'contact_number', 'email', 'address', 'status']
        widgets = {'address': forms.Textarea(attrs={'rows': 3})}
