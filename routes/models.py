from django.db import models


class Route(models.Model):
    """Route with departure, arrival, schedule and fare."""

    name = models.CharField(max_length=200, help_text="e.g., Rawalakot → Bagh")
    departure_point = models.CharField(max_length=100)
    arrival_point = models.CharField(max_length=100)
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    fare = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["departure_time"]

    def __str__(self):
        return f"{self.departure_point} → {self.arrival_point} ({self.departure_time})"
