from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from core.mixins import RoleRequiredMixin, log_activity
from .forms import DriverForm
from .models import Driver


class DriverListView(LoginRequiredMixin, ListView):
    model = Driver
    template_name = 'drivers/driver_list.html'
    context_object_name = 'drivers'

    def get_queryset(self):
        qs = Driver.objects.all()
        q = self.request.GET.get('q', '').strip()
        status = self.request.GET.get('status', '').strip()
        if q:
            qs = qs.filter(Q(full_name__icontains=q) | Q(cnic_number__icontains=q) | Q(license_number__icontains=q))
        if status:
            qs = qs.filter(status=status)
        return qs


class DriverCreateView(RoleRequiredMixin, CreateView):
    required_permission = 'can_manage_fleet'
    model = Driver
    form_class = DriverForm
    template_name = 'drivers/driver_form.html'
    success_url = reverse_lazy('drivers:list')

    def form_valid(self, form):
        resp = super().form_valid(form)
        log_activity(self.request, 'CREATE', 'Driver', self.object.full_name)
        messages.success(self.request, f"Driver '{self.object.full_name}' registered.")
        return resp


class DriverUpdateView(RoleRequiredMixin, UpdateView):
    required_permission = 'can_manage_fleet'
    model = Driver
    form_class = DriverForm
    template_name = 'drivers/driver_form.html'
    success_url = reverse_lazy('drivers:list')

    def form_valid(self, form):
        resp = super().form_valid(form)
        log_activity(self.request, 'UPDATE', 'Driver', self.object.full_name)
        messages.success(self.request, f"Driver '{self.object.full_name}' updated.")
        return resp


class DriverDeleteView(RoleRequiredMixin, DeleteView):
    required_permission = 'can_delete_records'
    model = Driver
    success_url = reverse_lazy('drivers:list')

    def form_valid(self, form):
        name = self.object.full_name
        resp = super().form_valid(form)
        log_activity(self.request, 'DELETE', 'Driver', name)
        messages.success(self.request, f"Driver '{name}' removed.")
        return resp
