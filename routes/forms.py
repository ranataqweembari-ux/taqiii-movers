from django import forms
from accounts.forms import StyledFormMixin
from .models import Route, RouteStop

class RouteForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Route
        fields = [
            'name', 'starting_city', 'starting_terminal',
            'destination_city', 'destination_terminal',
            'total_distance_km', 'estimated_duration_minutes',
            'description', 'status'
        ]
        widgets = {'description': forms.Textarea(attrs={'rows': 2})}


class RouteStopForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = RouteStop
        fields = ['terminal', 'sequence', 'offset_arrival_minutes', 'stop_duration_minutes']
