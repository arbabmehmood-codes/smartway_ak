from django.db import models

from routes.models import Route


class Vehicle(models.Model):
    """Transport vehicle (Bus, Hiace, Van)."""

    class VehicleType(models.TextChoices):
        BUS = "BUS", "Bus"
        HIACE = "HIACE", "Hiace"
        VAN = "VAN", "Van"

    vehicle_number = models.CharField(max_length=50, unique=True)
    vehicle_type = models.CharField(
        max_length=20,
        choices=VehicleType.choices,
        default=VehicleType.BUS,
    )
    total_seats = models.PositiveIntegerField()
    route = models.ForeignKey(
        Route,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="vehicles",
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["vehicle_number"]

    def __str__(self):
        return f"{self.vehicle_number} ({self.get_vehicle_type_display()})"
