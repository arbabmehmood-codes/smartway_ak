from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user model with role support for Passenger and Admin."""

    class Role(models.TextChoices):
        PASSENGER = "PASSENGER", "Passenger"
        ADMIN = "ADMIN", "Admin"

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.PASSENGER,
    )
    phone = models.CharField(max_length=20, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"

    @property
    def is_passenger(self):
        return self.role == self.Role.PASSENGER

    @property
    def is_admin_user(self):
        return self.role == self.Role.ADMIN or self.is_superuser
