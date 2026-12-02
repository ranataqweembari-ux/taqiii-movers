from django import forms
from accounts.forms import StyledFormMixin
from .models import Bus, MaintenanceRecord

class BusForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Bus
        fields = [
            'company', 'registration_number', 'fleet_number', 'model_name',
            'manufacturer', 'image', 'bus_type', 'seating_capacity',
            'seat_layout_config', 'status', 'has_ac', 'has_wifi',
            'additional_facilities', 'manufacturing_year', 'notes'
        ]
        widgets = {
            'additional_facilities': forms.Textarea(attrs={'rows': 2}),
            'notes': forms.Textarea(attrs={'rows': 2}),
        }


class MaintenanceForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = MaintenanceRecord
        fields = ['bus', 'service_date', 'workshop_name', 'cost', 'description', 'resolved']
        widgets = {
            'service_date': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(attrs={'rows': 2}),
        }
