from django.conf import settings
from django.db import models

class ActivityLog(models.Model):
    ACTION_CHOICES = [
        ('CREATE', 'Created'),
        ('UPDATE', 'Updated'),
        ('DELETE', 'Deleted'),
        ('STATUS', 'Status Changed'),
        ('EXPORT', 'Report Exported'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    action = models.CharField(max_length=15, choices=ACTION_CHOICES)
    module = models.CharField(max_length=50)
    object_repr = models.CharField(max_length=200)
    details = models.TextField(blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.get_action_display()} - {self.module}: {self.object_repr}"


class SystemSetting(models.Model):
    company_display_name = models.CharField(max_length=120, default='TAQIII MOVERS')
    support_email = models.EmailField(default='dispatch@taqiiimovers.pk')
    support_phone = models.CharField(max_length=30, default='+92-42-111-827-444')
    turnaround_buffer_minutes = models.PositiveIntegerField(default=30)
    license_expiry_alert_days = models.PositiveIntegerField(default=30)

    def __str__(self):
        return self.company_display_name
