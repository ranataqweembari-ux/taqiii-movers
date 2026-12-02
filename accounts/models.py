from django.contrib.auth.models import AbstractUser
from django.db import models

class Role(models.Model):
    SUPER_ADMIN = 'SUPER_ADMIN'
    ADMIN = 'ADMIN'
    OPS_MANAGER = 'OPS_MANAGER'
    DISPATCHER = 'DISPATCHER'
    VIEWER = 'VIEWER'

    ROLE_CHOICES = [
        (SUPER_ADMIN, 'Super Administrator'),
        (ADMIN, 'Admin'),
        (OPS_MANAGER, 'Operations Manager'),
        (DISPATCHER, 'Dispatcher'),
        (VIEWER, 'Viewer'),
    ]

    name = models.CharField(max_length=30, choices=ROLE_CHOICES, unique=True)
    description = models.TextField(blank=True)
    can_manage_users = models.BooleanField(default=False)
    can_manage_fleet = models.BooleanField(default=False)
    can_manage_routes = models.BooleanField(default=False)
    can_schedule_trips = models.BooleanField(default=False)
    can_delete_records = models.BooleanField(default=False)
    can_export_reports = models.BooleanField(default=True)

    def __str__(self):
        return self.get_name_display()


class User(AbstractUser):
    role = models.ForeignKey(Role, on_delete=models.PROTECT, null=True, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)

    def has_role_permission(self, perm_attr: str) -> bool:
        if self.is_superuser:
            return True
        if not self.role:
            return False
        return getattr(self.role, perm_attr, False)
