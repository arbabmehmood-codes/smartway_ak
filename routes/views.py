from django.shortcuts import get_object_or_404, render

from vehicles.models import Vehicle


def route_list(request):
    """List all active routes for passengers."""
    from .models import Route

    routes = Route.objects.filter(is_active=True).order_by("departure_time")
    return render(request, "routes/route_list.html", {"routes": routes})


def route_detail(request, pk):
    """Route detail with available vehicles for booking."""
    from .models import Route

    route = get_object_or_404(Route, pk=pk, is_active=True)
    vehicles = Vehicle.objects.filter(route=route, is_active=True)
    return render(
        request,
        "routes/route_detail.html",
        {"route": route, "vehicles": vehicles},
    )
