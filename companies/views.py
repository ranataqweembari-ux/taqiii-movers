from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from core.mixins import RoleRequiredMixin, log_activity
from .forms import BusCompanyForm
from .models import BusCompany


class CompanyListView(LoginRequiredMixin, ListView):
    model = BusCompany
    template_name = 'companies/company_list.html'
    context_object_name = 'companies'

    def get_queryset(self):
        qs = BusCompany.objects.annotate(bus_count=Count('buses'))
        q = self.request.GET.get('q', '').strip()
        if q:
            qs = qs.filter(name__icontains=q)
        return qs


class CompanyCreateView(RoleRequiredMixin, CreateView):
    required_permission = 'can_manage_fleet'
    model = BusCompany
    form_class = BusCompanyForm
    template_name = 'companies/company_form.html'
    success_url = reverse_lazy('companies:list')

    def form_valid(self, form):
        resp = super().form_valid(form)
        log_activity(self.request, 'CREATE', 'BusCompany', self.object.name)
        messages.success(self.request, f"Bus company '{self.object.name}' registered.")
        return resp


class CompanyUpdateView(RoleRequiredMixin, UpdateView):
    required_permission = 'can_manage_fleet'
    model = BusCompany
    form_class = BusCompanyForm
    template_name = 'companies/company_form.html'
    success_url = reverse_lazy('companies:list')

    def form_valid(self, form):
        resp = super().form_valid(form)
        log_activity(self.request, 'UPDATE', 'BusCompany', self.object.name)
        messages.success(self.request, f"Bus company '{self.object.name}' updated.")
        return resp


class CompanyDeleteView(RoleRequiredMixin, DeleteView):
    required_permission = 'can_delete_records'
    model = BusCompany
    success_url = reverse_lazy('companies:list')

    def form_valid(self, form):
        name = self.object.name
        resp = super().form_valid(form)
        log_activity(self.request, 'DELETE', 'BusCompany', name)
        messages.success(self.request, f"Bus company '{name}' deleted.")
        return resp
