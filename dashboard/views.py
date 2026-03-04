from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_http_methods

from accounts.models import User
from bookings.models import Booking
from core.models import ContactMessage
from dashboard.decorators import admin_required
from dashboard.forms import RouteForm, VehicleForm
from payments.models import Payment
from routes.models import Route
from vehicles.models import Vehicle


def admin_login_view(request):
    """Custom admin login - only Admin users can access."""
    if request.user.is_authenticated and (
        request.user.role == "ADMIN" or request.user.is_superuser
    ):
        return redirect("dashboard:index")
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user and (user.role == "ADMIN" or user.is_superuser):
            login(request, user)
            next_url = request.GET.get("next") or reverse("dashboard:index")
            return redirect(next_url)
        return render(
            request,
            "dashboard/login.html",
            {"error": "Invalid credentials or not an admin user."},
        )
    return render(request, "dashboard/login.html")


@require_http_methods(["POST"])
@login_required
def admin_logout_view(request):
    logout(request)
    return redirect("dashboard:login")


@admin_required
def dashboard_index(request):
    """Main dashboard with stats and overview."""
    total_bookings = Booking.objects.exclude(status="CANCELLED").count()
    total_revenue = (
        Payment.objects.filter(status="PAID").aggregate(total=Sum("amount"))["total"]
        or 0
    )
    total_passengers = User.objects.filter(role="PASSENGER").count()
    total_routes = Route.objects.filter(is_active=True).count()
    total_vehicles = Vehicle.objects.filter(is_active=True).count()

    recent_bookings = Booking.objects.select_related(
        "passenger", "route", "vehicle"
    ).order_by("-created_at")[:10]

    context = {
        "total_bookings": total_bookings,
        "total_revenue": total_revenue,
        "total_passengers": total_passengers,
        "total_routes": total_routes,
        "total_vehicles": total_vehicles,
        "recent_bookings": recent_bookings,
    }
    return render(request, "dashboard/index.html", context)


@admin_required
def routes_list(request):
    routes = Route.objects.all().order_by("departure_time")
    return render(request, "dashboard/routes_list.html", {"routes": routes})


@admin_required
def route_add(request):
    if request.method == "POST":
        form = RouteForm(request.POST)
        if form.is_valid():
            route = form.save(commit=False)
            route.name = f"{route.departure_point} → {route.arrival_point}"
            route.save()
            messages.success(request, "Route added successfully.")
            return redirect("dashboard:routes")
    else:
        form = RouteForm()
    return render(request, "dashboard/route_form.html", {"form": form, "title": "Add Route"})


@admin_required
def route_edit(request, pk):
    route = get_object_or_404(Route, pk=pk)
    if request.method == "POST":
        form = RouteForm(request.POST, instance=route)
        if form.is_valid():
            route = form.save(commit=False)
            route.name = f"{route.departure_point} → {route.arrival_point}"
            route.save()
            messages.success(request, "Route updated successfully.")
            return redirect("dashboard:routes")
    else:
        form = RouteForm(instance=route)
    return render(request, "dashboard/route_form.html", {"form": form, "title": "Edit Route", "route": route})


@admin_required
@require_http_methods(["POST"])
def route_delete(request, pk):
    route = get_object_or_404(Route, pk=pk)
    route.delete()
    messages.success(request, "Route deleted.")
    return redirect("dashboard:routes")


@admin_required
def vehicles_list(request):
    vehicles = Vehicle.objects.select_related("route").all()
    return render(request, "dashboard/vehicles_list.html", {"vehicles": vehicles})


@admin_required
def vehicle_add(request):
    if request.method == "POST":
        form = VehicleForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Vehicle added successfully.")
            return redirect("dashboard:vehicles")
    else:
        form = VehicleForm()
    return render(request, "dashboard/vehicle_form.html", {"form": form, "title": "Add Vehicle"})


@admin_required
def vehicle_edit(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    if request.method == "POST":
        form = VehicleForm(request.POST, instance=vehicle)
        if form.is_valid():
            form.save()
            messages.success(request, "Vehicle updated successfully.")
            return redirect("dashboard:vehicles")
    else:
        form = VehicleForm(instance=vehicle)
    return render(request, "dashboard/vehicle_form.html", {"form": form, "title": "Edit Vehicle", "vehicle": vehicle})


@admin_required
@require_http_methods(["POST"])
def vehicle_delete(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    vehicle.delete()
    messages.success(request, "Vehicle deleted.")
    return redirect("dashboard:vehicles")


@admin_required
def bookings_list(request):
    bookings = (
        Booking.objects.select_related("passenger", "route", "vehicle")
        .all()
        .order_by("-created_at")
    )
    return render(request, "dashboard/bookings_list.html", {"bookings": bookings})


@admin_required
def passengers_list(request):
    passengers = User.objects.filter(role="PASSENGER").order_by("-date_joined")
    return render(request, "dashboard/passengers_list.html", {"passengers": passengers})


@admin_required
def contact_messages(request):
    contact_messages_list = ContactMessage.objects.all().order_by("-created_at")
    return render(request, "dashboard/contact_messages.html", {"messages_list": contact_messages_list})
