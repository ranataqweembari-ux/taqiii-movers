from django.db import models, transaction
from companies.models import BusCompany

class Bus(models.Model):
    BUS_TYPES = [
        ('STANDARD', 'Standard'),
        ('EXECUTIVE', 'Executive'),
        ('BUSINESS', 'Business Class'),
        ('LUXURY', 'Luxury'),
        ('SLEEPER', 'Sleeper'),
    ]
    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('INACTIVE', 'Inactive'),
        ('MAINTENANCE', 'Under Maintenance'),
    ]

    company = models.ForeignKey(BusCompany, on_delete=models.PROTECT, related_name='buses')
    registration_number = models.CharField(max_length=30, unique=True, db_index=True)
    fleet_number = models.CharField(max_length=30, unique=True, db_index=True)
    model_name = models.CharField(max_length=100)
    manufacturer = models.CharField(max_length=100)
    image = models.ImageField(upload_to='fleet/buses/', null=True, blank=True)
    bus_type = models.CharField(max_length=20, choices=BUS_TYPES, default='EXECUTIVE')
    seating_capacity = models.PositiveIntegerField(default=40)
    seat_layout_config = models.CharField(max_length=10, default='2x2', help_text='2x2 or 2x1')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ACTIVE', db_index=True)
    has_ac = models.BooleanField(default=True)
    has_wifi = models.BooleanField(default=True)
    additional_facilities = models.TextField(blank=True)
    manufacturing_year = models.PositiveIntegerField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['fleet_number']

    def generate_seats(self):
        with transaction.atomic():
            self.seats.all().delete()
            cols = ['A', 'B', 'C', 'D'] if self.seat_layout_config == '2x2' else ['A', 'B', 'C']
            seats_to_create = []
            for idx in range(self.seating_capacity):
                row_num = (idx // len(cols)) + 1
                col_letter = cols[idx % len(cols)]
                seats_to_create.append(
                    BusSeat(
                        bus=self,
                        seat_number=f"{row_num}{col_letter}",
                        row_number=row_num,
                        column_label=col_letter,
                        is_window=(col_letter in ['A', cols[-1]]),
                    )
                )
            BusSeat.objects.bulk_create(seats_to_create)

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        old_cap = None
        old_cfg = None
        if not is_new:
            prev = Bus.objects.get(pk=self.pk)
            old_cap = prev.seating_capacity
            old_cfg = prev.seat_layout_config
        super().save(*args, **kwargs)
        if is_new or old_cap != self.seating_capacity or old_cfg != self.seat_layout_config:
            self.generate_seats()

    def __str__(self):
        return f"{self.fleet_number} ({self.registration_number})"


class BusSeat(models.Model):
    STATUS_CHOICES = [
        ('AVAILABLE', 'Available'),
        ('RESERVED', 'Reserved'),
        ('OCCUPIED', 'Occupied'),
    ]
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE, related_name='seats')
    seat_number = models.CharField(max_length=10)
    row_number = models.PositiveIntegerField()
    column_label = models.CharField(max_length=5)
    is_window = models.BooleanField(default=False)
    default_status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='AVAILABLE')

    class Meta:
        unique_together = ('bus', 'seat_number')
        ordering = ['row_number', 'column_label']


class MaintenanceRecord(models.Model):
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE, related_name='maintenance_logs')
    service_date = models.DateField()
    description = models.TextField()
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    workshop_name = models.CharField(max_length=150)
    resolved = models.BooleanField(default=False)

    class Meta:
        ordering = ['-service_date']
