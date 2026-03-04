from django.contrib import admin
from .models import Vehicle


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ["vehicle_number", "vehicle_type", "total_seats", "route", "is_active"]
    list_filter = ["vehicle_type", "is_active"]
    search_fields = ["vehicle_number"]
