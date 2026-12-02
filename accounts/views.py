from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, View
from core.mixins import RoleRequiredMixin, log_activity
from .forms import ProfileUpdateForm, StaffCreateForm, CustomPasswordChangeForm
from .models import User


class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True


class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('accounts:login')


class ProfileView(LoginRequiredMixin, View):
    template_name = 'accounts/profile.html'

    def get(self, request):
        return render(request, self.template_name, {
            'profile_form': ProfileUpdateForm(instance=request.user),
            'password_form': CustomPasswordChangeForm(user=request.user),
        })

    def post(self, request):
        if 'update_profile' in request.POST:
            p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user)
            if p_form.is_valid():
                p_form.save()
                log_activity(request, 'UPDATE', 'Profile', request.user.username, 'Updated profile details')
                messages.success(request, 'Profile updated successfully.')
                return redirect('accounts:profile')
            return render(request, self.template_name, {
                'profile_form': p_form,
                'password_form': CustomPasswordChangeForm(user=request.user),
            })
        elif 'change_password' in request.POST:
            pw_form = CustomPasswordChangeForm(user=request.user, data=request.POST)
            if pw_form.is_valid():
                user = pw_form.save()
                update_session_auth_hash(request, user)
                log_activity(request, 'UPDATE', 'Security', request.user.username, 'Changed account password')
                messages.success(request, 'Password changed successfully.')
                return redirect('accounts:profile')
            return render(request, self.template_name, {
                'profile_form': ProfileUpdateForm(instance=request.user),
                'password_form': pw_form,
            })
        return redirect('accounts:profile')


class StaffListView(RoleRequiredMixin, ListView):
    required_permission = 'can_manage_users'
    model = User
    template_name = 'accounts/staff_list.html'
    context_object_name = 'staff_users'


class StaffCreateView(RoleRequiredMixin, CreateView):
    required_permission = 'can_manage_users'
    model = User
    form_class = StaffCreateForm
    template_name = 'accounts/staff_form.html'
    success_url = reverse_lazy('accounts:staff_list')

    def form_valid(self, form):
        resp = super().form_valid(form)
        log_activity(self.request, 'CREATE', 'StaffUser', self.object.username, f"Assigned role: {self.object.role}")
        messages.success(self.request, f"Staff user {self.object.username} created.")
        return resp
