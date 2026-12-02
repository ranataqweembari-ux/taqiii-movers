from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, View
from core.mixins import RoleRequiredMixin, log_activity
from .forms import RouteForm, RouteStopForm
from .models import Route, RouteStop


class RouteListView(LoginRequiredMixin, ListView):
    model = Route
    template_name = 'routes/route_list.html'
    context_object_name = 'routes'

    def get_queryset(self):
        qs = Route.objects.select_related('starting_terminal', 'destination_terminal').prefetch_related('stops__terminal')
        q = self.request.GET.get('q', '').strip()
        if q:
            qs = qs.filter(Q(name__icontains=q) | Q(starting_city__icontains=q) | Q(destination_city__icontains=q))
        return qs


class RouteDetailView(LoginRequiredMixin, DetailView):
    model = Route
    template_name = 'routes/route_detail.html'
    context_object_name = 'route'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        next_seq = self.object.stops.count() + 1
        ctx['stop_form'] = RouteStopForm(initial={'sequence': next_seq, 'stop_duration_minutes': 15})
        return ctx


class RouteCreateView(RoleRequiredMixin, CreateView):
    required_permission = 'can_manage_routes'
    model = Route
    form_class = RouteForm
    template_name = 'routes/route_form.html'

    def get_success_url(self):
        return reverse_lazy('routes:detail', kwargs={'pk': self.object.pk})

    def form_valid(self, form):
        resp = super().form_valid(form)
        log_activity(self.request, 'CREATE', 'Route', self.object.name)
        messages.success(self.request, f"Route '{self.object.name}' created. You can now add intermediate stops below.")
        return resp


class RouteUpdateView(RoleRequiredMixin, UpdateView):
    required_permission = 'can_manage_routes'
    model = Route
    form_class = RouteForm
    template_name = 'routes/route_form.html'

    def get_success_url(self):
        return reverse_lazy('routes:detail', kwargs={'pk': self.object.pk})

    def form_valid(self, form):
        resp = super().form_valid(form)
        log_activity(self.request, 'UPDATE', 'Route', self.object.name)
        messages.success(self.request, f"Route '{self.object.name}' updated.")
        return resp


class RouteDeleteView(RoleRequiredMixin, DeleteView):
    required_permission = 'can_delete_records'
    model = Route
    success_url = reverse_lazy('routes:list')

    def form_valid(self, form):
        name = self.object.name
        resp = super().form_valid(form)
        log_activity(self.request, 'DELETE', 'Route', name)
        messages.success(self.request, f"Route '{name}' deleted.")
        return resp


class RouteStopAddView(RoleRequiredMixin, View):
    required_permission = 'can_manage_routes'

    def post(self, request, pk):
        route = get_object_or_404(Route, pk=pk)
        form = RouteStopForm(request.POST)
        if form.is_valid():
            stop = form.save(commit=False)
            stop.route = route
            stop.save()
            log_activity(request, 'UPDATE', 'RouteStop', f"{route.name} -> {stop.terminal.name}")
            messages.success(request, f"Intermediate stop '{stop.terminal.name}' added to route timeline.")
        else:
            messages.error(request, "Invalid stop sequence or duplicate stop number.")
        return redirect('routes:detail', pk=route.pk)


class RouteStopDeleteView(RoleRequiredMixin, View):
    required_permission = 'can_manage_routes'

    def post(self, request, stop_id):
        stop = get_object_or_404(RouteStop, pk=stop_id)
        route_id = stop.route.id
        stop.delete()
        messages.success(request, "Intermediate stop removed from route.")
        return redirect('routes:detail', pk=route_id)
