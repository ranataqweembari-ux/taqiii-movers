from django.db import models

class Terminal(models.Model):
    STATUS_CHOICES = [('ACTIVE', 'Active'), ('INACTIVE', 'Inactive')]
    name = models.CharField(max_length=150)
    city = models.CharField(max_length=100, db_index=True)
    address = models.TextField()
    contact_number = models.CharField(max_length=25)
    manager_name = models.CharField(max_length=120)
    google_maps_url = models.URLField(blank=True)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='ACTIVE')

    class Meta:
        unique_together = ('name', 'city')
        ordering = ['city', 'name']

    def __str__(self):
        return f"{self.name} ({self.city})"
