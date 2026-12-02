import json
from datetime import timedelta
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count
from django.db.models.functions import TruncMonth
from django.utils import timezone
from django.views.generic import TemplateView

from core.models import ActivityLog
from drivers.models import Driver
from fleet.models import Bus
from routes.models import Route
from scheduling.models import Trip
from terminals.models import Terminal


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/index.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        now = timezone.now()
        today = timezone.localdate()

        ctx['total_buses'] = Bus.objects.count()
        ctx['active_buses'] = Bus.objects.filter(status='ACTIVE').count()
        ctx['inactive_buses'] = Bus.objects.exclude(status='ACTIVE').count()
        ctx['maintenance_buses'] = Bus.objects.filter(status='MAINTENANCE').count()
        ctx['total_routes'] = Route.objects.filter(status='ACTIVE').count()
        ctx['total_terminals'] = Terminal.objects.filter(status='ACTIVE').count()
        ctx['total_drivers'] = Driver.objects.filter(status='ACTIVE').count()

        today_trips = Trip.objects.filter(departure_datetime__date=today)
        ctx['todays_scheduled_trips'] = today_trips.count()
        ctx['upcoming_departures_count'] = Trip.objects.filter(
            departure_datetime__gte=now, status__in=['SCHEDULED', 'BOARDING']
        ).count()
        ctx['completed_trips'] = Trip.objects.filter(status='COMPLETED').count()
        ctx['cancelled_trips'] = Trip.objects.filter(status='CANCELLED').count()

        ctx['upcoming_departures'] = (
            Trip.objects.select_related('bus', 'driver', 'route', 'starting_terminal', 'destination_terminal')
            .filter(departure_datetime__gte=now - timedelta(hours=2))
            .order_by('departure_datetime')[:8]
        )
        ctx['recent_trips'] = (
            Trip.objects.select_related('bus', 'driver', 'route')
            .order_by('-created_at')[:6]
        )
        ctx['recent_activities'] = ActivityLog.objects.select_related('user')[:8]

        six_months_ago = now - timedelta(days=180)
        monthly_qs = (
            Trip.objects.filter(departure_datetime__gte=six_months_ago)
            .annotate(month=TruncMonth('departure_datetime'))
            .values('month')
            .annotate(total=Count('id'))
            .order_by('month')
        )
        ctx['chart_labels'] = json.dumps([m['month'].strftime('%b %Y') for m in monthly_qs] or [now.strftime('%b %Y')])
        ctx['chart_data'] = json.dumps([m['total'] for m in monthly_qs] or [0])

        fleet_qs = Bus.objects.values('bus_type').annotate(count=Count('id'))
        ctx['fleet_labels'] = json.dumps([f['bus_type'].title() for f in fleet_qs] or ['Executive'])
        ctx['fleet_counts'] = json.dumps([f['count'] for f in fleet_qs] or [0])

        return ctx
