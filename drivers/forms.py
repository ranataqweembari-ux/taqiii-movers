from django import forms
from accounts.forms import StyledFormMixin
from .models import Driver

class DriverForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Driver
        fields = [
            'full_name', 'photo', 'cnic_number', 'license_number',
            'license_expiry_date', 'contact_number', 'emergency_contact',
            'address', 'experience_years', 'status'
        ]
        widgets = {
            'license_expiry_date': forms.DateInput(attrs={'type': 'date'}),
            'address': forms.Textarea(attrs={'rows': 2}),
        }
