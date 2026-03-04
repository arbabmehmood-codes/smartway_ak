from django.contrib import admin
from .models import Route


@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ["departure_point", "arrival_point", "departure_time", "fare", "is_active"]
    list_filter = ["is_active"]
    search_fields = ["departure_point", "arrival_point"]
