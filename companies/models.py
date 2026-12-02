from django.db import models

class BusCompany(models.Model):
    STATUS_CHOICES = [('ACTIVE', 'Active'), ('INACTIVE', 'Inactive'), ('SUSPENDED', 'Suspended')]
    name = models.CharField(max_length=150, unique=True)
    logo = models.ImageField(upload_to='companies/logos/', null=True, blank=True)
    contact_number = models.CharField(max_length=25)
    email = models.EmailField()
    address = models.TextField()
    registration_number = models.CharField(max_length=80, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ACTIVE')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name
