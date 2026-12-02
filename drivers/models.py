from django.db import models
from django.utils import timezone

class Driver(models.Model):
    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('INACTIVE', 'Inactive'),
        ('ON_LEAVE', 'On Leave'),
    ]
    full_name = models.CharField(max_length=150, db_index=True)
    photo = models.ImageField(upload_to='drivers/photos/', null=True, blank=True)
    cnic_number = models.CharField(max_length=20, unique=True)
    license_number = models.CharField(max_length=40, unique=True)
    license_expiry_date = models.DateField()
    contact_number = models.CharField(max_length=25)
    emergency_contact = models.CharField(max_length=25)
    address = models.TextField()
    experience_years = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='ACTIVE', db_index=True)

    class Meta:
        ordering = ['full_name']

    @property
    def is_eligible_for_trip(self) -> bool:
        return self.status == 'ACTIVE' and self.license_expiry_date >= timezone.localdate()

    def __str__(self):
        return f"{self.full_name} ({self.license_number})"
