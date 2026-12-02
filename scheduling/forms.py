from django import forms
from accounts.forms import StyledFormMixin
from drivers.models import Driver
from fleet.models import Bus
from .models import Trip

class TripForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Trip
        fields = [
            'route', 'bus', 'driver',
            'departure_datetime', 'estimated_arrival_datetime',
            'status', 'notes'
        ]
        widgets = {
            'departure_datetime': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'estimated_arrival_datetime': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'notes': forms.Textarea(attrs={'rows': 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['bus'].queryset = Bus.objects.filter(status='ACTIVE').select_related('company')
        self.fields['driver'].queryset = Driver.objects.filter(status='ACTIVE')
