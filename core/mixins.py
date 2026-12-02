from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import redirect
from .models import ActivityLog


def log_activity(request, action: str, module: str, obj_repr: str, details: str = ''):
    ip = None
    if request:
        xff = request.META.get('HTTP_X_FORWARDED_FOR')
        ip = xff.split(',')[0] if xff else request.META.get('REMOTE_ADDR')
    ActivityLog.objects.create(
        user=request.user if request and request.user.is_authenticated else None,
        action=action,
        module=module,
        object_repr=str(obj_repr)[:200],
        details=details,
        ip_address=ip,
    )


class RoleRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    required_permission = None

    def test_func(self):
        if not self.required_permission:
            return True
        return self.request.user.has_role_permission(self.required_permission)

    def handle_no_permission(self):
        if self.request.user.is_authenticated:
            messages.error(self.request, "Access Denied: Your role does not have permission for this action.")
            return redirect('dashboard:index')
        return super().handle_no_permission()
