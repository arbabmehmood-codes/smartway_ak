from django.conf import settings
from django.db import models


class Notification(models.Model):
    """System notifications for passengers and admins."""

    class Type(models.TextChoices):
        BOOKING_CONFIRMATION = "BOOKING_CONFIRMATION", "Booking Confirmation"
        CANCELLATION = "CANCELLATION", "Cancellation"
        SCHEDULE_CHANGE = "SCHEDULE_CHANGE", "Schedule Change"
        ANNOUNCEMENT = "ANNOUNCEMENT", "Announcement"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notifications",
        null=True,
        blank=True,
    )
    title = models.CharField(max_length=200)
    message = models.TextField()
    notification_type = models.CharField(
        max_length=30,
        choices=Type.choices,
        default=Type.ANNOUNCEMENT,
    )
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} - {self.user}"
