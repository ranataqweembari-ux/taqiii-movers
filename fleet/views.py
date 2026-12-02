from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, View
from core.mixins import RoleRequiredMixin, log_activity
from .forms import BusForm, MaintenanceForm
from .models import Bus, BusSeat, MaintenanceRecord


class BusListView(LoginRequiredMixin, ListView):
    model = Bus
    template_name = 'fleet/bus_list.html'
    context_object_name = 'buses'
    paginate_by = 12

    def get_queryset(self):
        qs = Bus.objects.select_related('company')
        q = self.request.GET.get('q', '').strip()
        status = self.request.GET.get('status', '').strip()
        bus_type = self.request.GET.get('bus_type', '').strip()
        if q:
            qs = qs.filter(
                Q(registration_number__icontains=q) |
                Q(fleet_number__icontains=q) |
                Q(model_name__icontains=q) |
                Q(company__name__icontains=q)
            )
        if status:
            qs = qs.filter(status=status)
        if bus_type:
            qs = qs.filter(bus_type=bus_type)
        return qs


class BusDetailView(LoginRequiredMixin, DetailView):
    model = Bus
    template_name = 'fleet/bus_detail.html'
    context_object_name = 'bus'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['seats'] = self.object.seats.all()
        ctx['maintenance_logs'] = self.object.maintenance_logs.all()
        ctx['maintenance_form'] = MaintenanceForm(initial={'bus': self.object})
        return ctx


class BusCreateView(RoleRequiredMixin, CreateView):
    required_permission = 'can_manage_fleet'
    model = Bus
    form_class = BusForm
    template_name = 'fleet/bus_form.html'
    success_url = reverse_lazy('fleet:list')

    def form_valid(self, form):
        resp = super().form_valid(form)
        log_activity(self.request, 'CREATE', 'Bus', f"{self.object.fleet_number} ({self.object.registration_number})")
        messages.success(self.request, f"Bus {self.object.fleet_number} added with {self.object.seating_capacity} auto-generated seats.")
        return resp


class BusUpdateView(RoleRequiredMixin, UpdateView):
    required_permission = 'can_manage_fleet'
    model = Bus
    form_class = BusForm
    template_name = 'fleet/bus_form.html'
    success_url = reverse_lazy('fleet:list')

    def form_valid(self, form):
        resp = super().form_valid(form)
        log_activity(self.request, 'UPDATE', 'Bus', f"{self.object.fleet_number} ({self.object.registration_number})")
        messages.success(self.request, f"Bus {self.object.fleet_number} updated.")
        return resp


class BusDeleteView(RoleRequiredMixin, DeleteView):
    required_permission = 'can_delete_records'
    model = Bus
    success_url = reverse_lazy('fleet:list')

    def form_valid(self, form):
        label = str(self.object)
        resp = super().form_valid(form)
        log_activity(self.request, 'DELETE', 'Bus', label)
        messages.success(self.request, f"Bus {label} removed from fleet.")
        return resp


class ToggleSeatStatusView(RoleRequiredMixin, View):
    required_permission = 'can_manage_fleet'

    def post(self, request, seat_id):
        seat = get_object_or_404(BusSeat, pk=seat_id)
        order = ['AVAILABLE', 'RESERVED', 'OCCUPIED']
        next_status = order[(order.index(seat.default_status) + 1) % len(order)]
        seat.default_status = next_status
        seat.save(update_fields=['default_status'])
        return JsonResponse({'seat_id': seat.id, 'seat_number': seat.seat_number, 'status': next_status})


class MaintenanceCreateView(RoleRequiredMixin, CreateView):
    required_permission = 'can_manage_fleet'
    model = MaintenanceRecord
    form_class = MaintenanceForm

    def get_success_url(self):
        return reverse_lazy('fleet:detail', kwargs={'pk': self.object.bus.pk})

    def form_valid(self, form):
        resp = super().form_valid(form)
        if not self.object.resolved:
            self.object.bus.status = 'MAINTENANCE'
            self.object.bus.save(update_fields=['status'])
        log_activity(self.request, 'CREATE', 'Maintenance', str(self.object.bus), self.object.description)
        messages.success(self.request, 'Maintenance log recorded.')
        return resp
