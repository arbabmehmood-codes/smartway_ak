from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ["id", "passenger", "route", "vehicle", "seat_number", "travel_date", "status"]
    list_filter = ["status", "travel_date"]
    search_fields = ["passenger__username"]
