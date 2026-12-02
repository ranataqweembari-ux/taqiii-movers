from django.contrib import admin
from .models import Bus, BusSeat, MaintenanceRecord
admin.site.register(Bus)
admin.site.register(BusSeat)
admin.site.register(MaintenanceRecord)
