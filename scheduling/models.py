import uuid
from datetime import timedelta
from django.core.exceptions import ValidationError
from django.db import models, transaction
from django.utils import timezone
from fleet.models import Bus
from drivers.models import Driver
from routes.models import Route
from terminals.models import Terminal

class Trip(models.Model):
    STATUS_CHOICES = [
        ('SCHEDULED', 'Scheduled'),
        ('BOARDING', 'Boarding'),
        ('IN_PROGRESS', 'In Progress'),
        ('COMPLETED', 'Completed'),
        ('DELAYED', 'Delayed'),
        ('CANCELLED', 'Cancelled'),
    ]

    trip_code = models.CharField(max_length=20, unique=True, editable=False, db_index=True)
    bus = models.ForeignKey(Bus, on_delete=models.PROTECT, related_name='trips')
    driver = models.ForeignKey(Driver, on_delete=models.PROTECT, related_name='trips')
    route = models.ForeignKey(Route, on_delete=models.PROTECT, related_name='trips')
    starting_terminal = models.ForeignKey(Terminal, on_delete=models.PROTECT, related_name='departing_trips')
    destination_terminal = models.ForeignKey(Terminal, on_delete=models.PROTECT, related_name='arriving_trips')
    departure_datetime = models.DateTimeField(db_index=True)
    estimated_arrival_datetime = models.DateTimeField(db_index=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='SCHEDULED', db_index=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['departure_datetime']
        indexes = [models.Index(fields=['departure_datetime', 'status'])]

    def clean(self):
        errors = {}
        if self.bus_id:
            if self.bus.status == 'MAINTENANCE':
                errors['bus'] = f"Bus {self.bus.fleet_number} is currently Under Maintenance and cannot be scheduled."
            elif self.bus.status != 'ACTIVE':
                errors['bus'] = f"Bus {self.bus.fleet_number} is Inactive and cannot be scheduled."

        if self.driver_id:
            if self.driver.status != 'ACTIVE':
                errors['driver'] = f"Driver {self.driver.full_name} is {self.driver.get_status_display()} and cannot be assigned."
            elif self.driver.license_expiry_date < timezone.localdate():
                errors['driver'] = f"Driver {self.driver.full_name}'s license expired on {self.driver.license_expiry_date}."

        if self.departure_datetime and self.estimated_arrival_datetime:
            if self.estimated_arrival_datetime <= self.departure_datetime:
                errors['estimated_arrival_datetime'] = "Estimated arrival must be after departure time."

            buffer = timedelta(minutes=30)
            window_start = self.departure_datetime - buffer
            window_end = self.estimated_arrival_datetime + buffer

            active_statuses = ['SCHEDULED', 'BOARDING', 'IN_PROGRESS', 'DELAYED']
            overlapping_qs = Trip.objects.filter(
                status__in=active_statuses,
                departure_datetime__lt=window_end,
                estimated_arrival_datetime__gt=window_start,
            ).exclude(pk=self.pk)

            if self.bus_id and overlapping_qs.filter(bus=self.bus).exists():
                conflict = overlapping_qs.filter(bus=self.bus).first()
                errors['bus'] = f"Conflict: Bus {self.bus.registration_number} is already scheduled on {conflict.trip_code} during this window."

            if self.driver_id and overlapping_qs.filter(driver=self.driver).exists():
                conflict = overlapping_qs.filter(driver=self.driver).first()
                errors['driver'] = f"Conflict: Driver {self.driver.full_name} is already assigned to {conflict.trip_code} during this window."

        if errors:
            raise ValidationError(errors)

    def save(self, *args, **kwargs):
        if not self.trip_code:
            self.trip_code = f"TQM-{uuid.uuid4().hex[:6].upper()}"
        if not self.starting_terminal_id and self.route_id:
            self.starting_terminal = self.route.starting_terminal
        if not self.destination_terminal_id and self.route_id:
            self.destination_terminal = self.route.destination_terminal

        self.full_clean()
        is_new = self.pk is None
        with transaction.atomic():
            super().save(*args, **kwargs)
            if is_new:
                self.populate_trip_stops()

    def populate_trip_stops(self):
        stops = []
        for rs in self.route.stops.select_related('terminal').all():
            arr = self.departure_datetime + timedelta(minutes=rs.offset_arrival_minutes)
            dep = arr + timedelta(minutes=rs.stop_duration_minutes)
            stops.append(
                TripStop(
                    trip=self,
                    terminal=rs.terminal,
                    sequence=rs.sequence,
                    scheduled_arrival=arr,
                    scheduled_departure=dep,
                )
            )
        TripStop.objects.bulk_create(stops)

    def __str__(self):
        return f"{self.trip_code} | {self.route.name}"


class TripStop(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='trip_stops')
    terminal = models.ForeignKey(Terminal, on_delete=models.PROTECT)
    sequence = models.PositiveIntegerField()
    scheduled_arrival = models.DateTimeField()
    scheduled_departure = models.DateTimeField()
    actual_arrival = models.DateTimeField(null=True, blank=True)
    actual_departure = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['sequence']
