from django import forms

from routes.models import Route
from vehicles.models import Vehicle


class RouteForm(forms.ModelForm):
    class Meta:
        model = Route
        fields = [
            "departure_point",
            "arrival_point",
            "departure_time",
            "arrival_time",
            "fare",
            "is_active",
        ]
        widgets = {
            "departure_time": forms.TimeInput(attrs={"type": "time"}),
            "arrival_time": forms.TimeInput(attrs={"type": "time"}),
        }


class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = [
            "vehicle_number",
            "vehicle_type",
            "total_seats",
            "route",
            "is_active",
        ]
