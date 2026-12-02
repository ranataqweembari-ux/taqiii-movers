from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import render, redirect
from django.views.generic import ListView, View

from drivers.models import Driver
from fleet.models import Bus
from routes.models import Route
from scheduling.models import Trip
from terminals.models import Terminal
from .mixins import RoleRequiredMixin, log_activity
from .models import ActivityLog, SystemSetting


class GlobalSearchView(LoginRequiredMixin, View):
    template_name = 'core/search_results.html'

    def get(self, request):
        q = request.GET.get('q', '').strip()
        context = {'query': q}
        if q:
            context['buses'] = Bus.objects.select_related('company').filter(
                Q(registration_number__icontains=q) |
                Q(fleet_number__icontains=q) |
                Q(model_name__icontains=q)
            )[:15]
            context['drivers'] = Driver.objects.filter(
                Q(full_name__icontains=q) |
                Q(cnic_number__icontains=q) |
                Q(license_number__icontains=q)
            )[:15]
            context['routes'] = Route.objects.filter(
                Q(name__icontains=q) |
                Q(starting_city__icontains=q) |
                Q(destination_city__icontains=q)
            )[:15]
            context['terminals'] = Terminal.objects.filter(
                Q(name__icontains=q) |
                Q(city__icontains=q)
            )[:15]
            context['trips'] = Trip.objects.select_related('bus', 'driver', 'route').filter(
                Q(trip_code__icontains=q) |
                Q(bus__registration_number__icontains=q) |
                Q(driver__full_name__icontains=q) |
                Q(route__name__icontains=q) |
                Q(destination_terminal__city__icontains=q)
            )[:20]
        return render(request, self.template_name, context)


class ActivityLogListView(LoginRequiredMixin, ListView):
    model = ActivityLog
    template_name = 'core/activity_logs.html'
    context_object_name = 'logs'
    paginate_by = 25


class SystemSettingsView(RoleRequiredMixin, View):
    required_permission = 'can_manage_users'
    template_name = 'core/settings.html'

    def get(self, request):
        setting, _ = SystemSetting.objects.get_or_create(pk=1)
        return render(request, self.template_name, {'setting': setting})

    def post(self, request):
        setting, _ = SystemSetting.objects.get_or_create(pk=1)
        setting.company_display_name = request.POST.get('company_display_name', 'TAQIII MOVERS')
        setting.support_email = request.POST.get('support_email', 'dispatch@taqiiimovers.pk')
        setting.support_phone = request.POST.get('support_phone', '+92-42-111-827-444')
        setting.turnaround_buffer_minutes = int(request.POST.get('turnaround_buffer_minutes', 30))
        setting.license_expiry_alert_days = int(request.POST.get('license_expiry_alert_days', 30))
        setting.save()
        log_activity(request, 'UPDATE', 'SystemSettings', setting.company_display_name, 'Updated system configuration')
        messages.success(request, 'System settings updated successfully.')
        return redirect('core:settings')


def custom_404(request, exception):
    return render(request, '404.html', status=404)


def custom_500(request):
    return render(request, '500.html', status=500)
