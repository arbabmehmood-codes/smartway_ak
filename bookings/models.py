from django.conf import settings
from django.db import models

from routes.models import Route
from vehicles.models import Vehicle


class Booking(models.Model):
    """Seat booking for a passenger on a route/vehicle."""

    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        CONFIRMED = "CONFIRMED", "Confirmed"
        CANCELLED = "CANCELLED", "Cancelled"
        COMPLETED = "COMPLETED", "Completed"

    passenger = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="bookings",
    )
    route = models.ForeignKey(
        Route,
        on_delete=models.CASCADE,
        related_name="bookings",
    )
    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.CASCADE,
        related_name="bookings",
    )
    seat_number = models.PositiveIntegerField()
    travel_date = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        unique_together = [["vehicle", "travel_date", "seat_number"]]

    def __str__(self):
        return f"Booking #{self.id} - {self.passenger.username} - Seat {self.seat_number}"
