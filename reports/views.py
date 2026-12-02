from datetime import timedelta
from django.db.models import Count
from django.http import HttpResponse
from django.utils import timezone
from django.views.generic import TemplateView, View
from core.mixins import RoleRequiredMixin, log_activity
from drivers.models import Driver
from fleet.models import Bus
from routes.models import Route
from scheduling.models import Trip
from .services import export_trips_excel, export_trips_pdf


def get_filtered_report_trips(report_type: str):
    now = timezone.now()
    today = timezone.localdate()
    qs = Trip.objects.select_related('bus', 'bus__company', 'driver', 'route').order_by('-departure_datetime')
    if report_type == 'daily':
        return qs.filter(departure_datetime__date=today), f"Daily Trip Report ({today})"
    elif report_type == 'weekly':
        return qs.filter(departure_datetime__gte=now - timedelta(days=7)), "Weekly Trip Report (Last 7 Days)"
    elif report_type == 'monthly':
        return qs.filter(departure_datetime__gte=now - timedelta(days=30)), "Monthly Trip Report (Last 30 Days)"
    elif report_type == 'cancelled':
        return qs.filter(status='CANCELLED'), "Cancelled Trips Audit Report"
    return qs, "Complete Fleet & Operations Trip Report"


class ReportsHubView(RoleRequiredMixin, TemplateView):
    required_permission = 'can_export_reports'
    template_name = 'reports/reports_hub.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        report_type = self.request.GET.get('type', 'all')
        trips, title = get_filtered_report_trips(report_type)
        ctx['report_type'] = report_type
        ctx['report_title'] = title
        ctx['trips'] = trips[:50]
        ctx['bus_utilization'] = Bus.objects.annotate(trip_count=Count('trips')).order_by('-trip_count')
        ctx['driver_assignments'] = Driver.objects.annotate(trip_count=Count('trips')).order_by('-trip_count')
        ctx['route_performance'] = Route.objects.annotate(trip_count=Count('trips')).order_by('-trip_count')
        return ctx


class ReportExportView(RoleRequiredMixin, View):
    required_permission = 'can_export_reports'

    def get(self, request):
        report_type = request.GET.get('type', 'all')
        fmt = request.GET.get('format', 'pdf').lower()
        trips, title = get_filtered_report_trips(report_type)
        log_activity(request, 'EXPORT', 'Reports', f"{title} ({fmt.upper()})")

        if fmt == 'xlsx':
            buf = export_trips_excel(trips, title)
            response = HttpResponse(
                buf.getvalue(),
                content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
            )
            response['Content-Disposition'] = f'attachment; filename="taqiii_{report_type}_report.xlsx"'
            return response

        buf = export_trips_pdf(trips, title)
        response = HttpResponse(buf.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="taqiii_{report_type}_report.pdf"'
        return response
