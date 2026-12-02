from datetime import timedelta
from django.utils import timezone
from drivers.models import Driver
from fleet.models import Bus
from .models import ActivityLog, SystemSetting


def global_enterprise_context(request):
    if not request.user.is_authenticated:
        return {}
    today = timezone.localdate()
    expiring_drivers = Driver.objects.filter(
        status='ACTIVE', license_expiry_date__lte=today + timedelta(days=30)
    ).count()
    maintenance_buses = Bus.objects.filter(status='MAINTENANCE').count()
    notifications = []
    if expiring_drivers:
        notifications.append({
            'level': 'warning',
            'text': f"{expiring_drivers} driver license(s) expiring within 30 days.",
            'url': '/drivers/',
        })
    if maintenance_buses:
        notifications.append({
            'level': 'info',
            'text': f"{maintenance_buses} bus(es) currently under maintenance.",
            'url': '/fleet/?status=MAINTENANCE',
        })
    setting = SystemSetting.objects.first()
    return {
        'sys_setting': setting,
        'notifications': notifications,
        'notification_count': len(notifications),
        'recent_nav_logs': ActivityLog.objects.select_related('user')[:5],
    }
