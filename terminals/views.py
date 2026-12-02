from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from core.mixins import RoleRequiredMixin, log_activity
from .forms import TerminalForm
from .models import Terminal


class TerminalListView(LoginRequiredMixin, ListView):
    model = Terminal
    template_name = 'terminals/terminal_list.html'
    context_object_name = 'terminals'

    def get_queryset(self):
        qs = Terminal.objects.all()
        q = self.request.GET.get('q', '').strip()
        if q:
            qs = qs.filter(Q(name__icontains=q) | Q(city__icontains=q) | Q(manager_name__icontains=q))
        return qs


class TerminalCreateView(RoleRequiredMixin, CreateView):
    required_permission = 'can_manage_routes'
    model = Terminal
    form_class = TerminalForm
    template_name = 'terminals/terminal_form.html'
    success_url = reverse_lazy('terminals:list')

    def form_valid(self, form):
        resp = super().form_valid(form)
        log_activity(self.request, 'CREATE', 'Terminal', str(self.object))
        messages.success(self.request, f"Terminal '{self.object}' created.")
        return resp


class TerminalUpdateView(RoleRequiredMixin, UpdateView):
    required_permission = 'can_manage_routes'
    model = Terminal
    form_class = TerminalForm
    template_name = 'terminals/terminal_form.html'
    success_url = reverse_lazy('terminals:list')

    def form_valid(self, form):
        resp = super().form_valid(form)
        log_activity(self.request, 'UPDATE', 'Terminal', str(self.object))
        messages.success(self.request, f"Terminal '{self.object}' updated.")
        return resp


class TerminalDeleteView(RoleRequiredMixin, DeleteView):
    required_permission = 'can_delete_records'
    model = Terminal
    success_url = reverse_lazy('terminals:list')

    def form_valid(self, form):
        name = str(self.object)
        resp = super().form_valid(form)
        log_activity(self.request, 'DELETE', 'Terminal', name)
        messages.success(self.request, f"Terminal '{name}' deleted.")
        return resp
