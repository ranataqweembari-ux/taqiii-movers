from django.db import models
from terminals.models import Terminal

class Route(models.Model):
    STATUS_CHOICES = [('ACTIVE', 'Active'), ('INACTIVE', 'Inactive')]
    name = models.CharField(max_length=150, unique=True)
    starting_city = models.CharField(max_length=100)
    starting_terminal = models.ForeignKey(Terminal, on_delete=models.PROTECT, related_name='origin_routes')
    destination_city = models.CharField(max_length=100)
    destination_terminal = models.ForeignKey(Terminal, on_delete=models.PROTECT, related_name='dest_routes')
    total_distance_km = models.DecimalField(max_digits=7, decimal_places=2)
    estimated_duration_minutes = models.PositiveIntegerField()
    description = models.TextField(blank=True)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='ACTIVE')

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.starting_city} -> {self.destination_city})"


class RouteStop(models.Model):
    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='stops')
    terminal = models.ForeignKey(Terminal, on_delete=models.PROTECT)
    sequence = models.PositiveIntegerField()
    offset_arrival_minutes = models.PositiveIntegerField(help_text='Minutes after origin departure')
    stop_duration_minutes = models.PositiveIntegerField(default=15)

    class Meta:
        unique_together = ('route', 'sequence')
        ordering = ['sequence']

    def __str__(self):
        return f"Stop #{self.sequence}: {self.terminal.name}"
