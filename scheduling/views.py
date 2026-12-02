from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, View
from core.mixins import RoleRequiredMixin, log_activity
from .forms import TripForm
from .models import Trip


class TripListView(LoginRequiredMixin, ListView):
    model = Trip
    template_name = 'scheduling/trip_list.html'
    context_object_name = 'trips'
    paginate_by = 15

    def get_queryset(self):
        qs = Trip.objects.select_related(
            'bus', 'bus__company', 'driver', 'route', 'starting_terminal', 'destination_terminal'
        ).prefetch_related('trip_stops__terminal')

        q = self.request.GET.get('q', '').strip()
        status = self.request.GET.get('status', '').strip()
        date_filter = self.request.GET.get('date', '').strip()

        if q:
            qs = qs.filter(
                Q(trip_code__icontains=q) |
                Q(bus__registration_number__icontains=q) |
                Q(driver__full_name__icontains=q) |
                Q(route__name__icontains=q)
            )
        if status:
            qs = qs.filter(status=status)
        if date_filter == 'today':
            qs = qs.filter(departure_datetime__date=timezone.localdate())
        elif date_filter:
            qs = qs.filter(departure_datetime__date=date_filter)
        return qs


class TripDetailView(LoginRequiredMixin, DetailView):
    model = Trip
    template_name = 'scheduling/trip_detail.html'
    context_object_name = 'trip'


class TripCreateView(RoleRequiredMixin, CreateView):
    required_permission = 'can_schedule_trips'
    model = Trip
    form_class = TripForm
    template_name = 'scheduling/trip_form.html'
    success_url = reverse_lazy('scheduling:list')

    def form_valid(self, form):
        resp = super().form_valid(form)
        log_activity(self.request, 'CREATE', 'Trip', f"{self.object.trip_code} ({self.object.route.name})")
        messages.success(self.request, f"Trip {self.object.trip_code} scheduled successfully.")
        return resp


class TripUpdateView(RoleRequiredMixin, UpdateView):
    required_permission = 'can_schedule_trips'
    model = Trip
    form_class = TripForm
    template_name = 'scheduling/trip_form.html'
    success_url = reverse_lazy('scheduling:list')

    def form_valid(self, form):
        resp = super().form_valid(form)
        log_activity(self.request, 'UPDATE', 'Trip', self.object.trip_code)
        messages.success(self.request, f"Trip {self.object.trip_code} updated.")
        return resp


class TripStatusUpdateView(RoleRequiredMixin, View):
    required_permission = 'can_schedule_trips'

    def post(self, request, pk):
        trip = get_object_or_404(Trip, pk=pk)
        new_status = request.POST.get('status')
        valid_statuses = dict(Trip.STATUS_CHOICES).keys()
        if new_status in valid_statuses:
            trip.status = new_status
            trip.save()
            log_activity(request, 'STATUS', 'Trip', trip.trip_code, f"Status changed to {new_status}")
            messages.success(request, f"Trip {trip.trip_code} status updated to {trip.get_status_display()}.")
        return redirect('scheduling:list')


class TripDeleteView(RoleRequiredMixin, DeleteView):
    required_permission = 'can_delete_records'
    model = Trip
    success_url = reverse_lazy('scheduling:list')

    def form_valid(self, form):
        code = self.object.trip_code
        resp = super().form_valid(form)
        log_activity(self.request, 'DELETE', 'Trip', code)
        messages.success(self.request, f"Trip {code} deleted.")
        return resp
