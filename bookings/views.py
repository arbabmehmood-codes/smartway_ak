from datetime import date

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from notifications.models import Notification

from .models import Booking
from payments.models import Payment
from routes.models import Route
from vehicles.models import Vehicle


@login_required(login_url="/login/")
def my_bookings(request):
    """List passenger's bookings."""
    if request.user.role == "ADMIN" or request.user.is_superuser:
        return redirect("dashboard:index")
    bookings = (
        Booking.objects.filter(passenger=request.user)
        .select_related("route", "vehicle")
        .order_by("-created_at")
    )
    return render(
        request,
        "bookings/my_bookings.html",
        {"bookings": bookings, "today": date.today()},
    )


@login_required(login_url="/login/")
def book_seat(request, route_pk, vehicle_pk):
    """Book a seat on a vehicle for a route."""
    if request.user.role == "ADMIN" or request.user.is_superuser:
        return redirect("dashboard:index")
    route = get_object_or_404(Route, pk=route_pk, is_active=True)
    vehicle = get_object_or_404(
        Vehicle, pk=vehicle_pk, route=route, is_active=True
    )
    if request.method == "POST":
        travel_date_str = request.POST.get("travel_date")
        seat_number = request.POST.get("seat_number")
        if not travel_date_str or not seat_number:
            messages.error(request, "Please select travel date and seat.")
            return redirect("bookings:book_seat", route_pk=route_pk, vehicle_pk=vehicle_pk)
        try:
            travel_date = date.fromisoformat(travel_date_str)
            seat_number = int(seat_number)
        except (ValueError, TypeError):
            messages.error(request, "Invalid date or seat.")
            return redirect("bookings:book_seat", route_pk=route_pk, vehicle_pk=vehicle_pk)
        if travel_date < date.today():
            messages.error(request, "Cannot book for past dates.")
            return redirect("bookings:book_seat", route_pk=route_pk, vehicle_pk=vehicle_pk)
        if seat_number < 1 or seat_number > vehicle.total_seats:
            messages.error(request, "Invalid seat number.")
            return redirect("bookings:book_seat", route_pk=route_pk, vehicle_pk=vehicle_pk)
        if Booking.objects.filter(
            vehicle=vehicle, travel_date=travel_date, seat_number=seat_number
        ).exclude(status="CANCELLED").exists():
            messages.error(request, "Seat already booked.")
            return redirect("bookings:book_seat", route_pk=route_pk, vehicle_pk=vehicle_pk)
        booking = Booking.objects.create(
            passenger=request.user,
            route=route,
            vehicle=vehicle,
            seat_number=seat_number,
            travel_date=travel_date,
            status=Booking.Status.CONFIRMED,
        )
        Payment.objects.create(
            booking=booking,
            amount=route.fare,
            status=Payment.Status.PAID,
            payment_method="Cash",
        )
        Notification.objects.create(
            user=request.user,
            title="Booking Confirmed",
            message=f"Your seat {seat_number} on {route.departure_point} → {route.arrival_point} for {travel_date} is confirmed.",
            notification_type=Notification.Type.BOOKING_CONFIRMATION,
        )
        messages.success(request, "Booking confirmed!")
        return redirect("bookings:my_bookings")
    travel_date_str = request.GET.get("date", "")
    booked_seats = []
    if travel_date_str:
        try:
            travel_date = date.fromisoformat(travel_date_str)
            if travel_date >= date.today():
                booked_seats = list(
                    Booking.objects.filter(
                        vehicle=vehicle,
                        travel_date=travel_date,
                    )
                    .exclude(status="CANCELLED")
                    .values_list("seat_number", flat=True)
                )
        except ValueError:
            pass
    seats = list(range(1, vehicle.total_seats + 1))
    return render(
        request,
        "bookings/book_seat.html",
        {
            "route": route,
            "vehicle": vehicle,
            "booked_seats": booked_seats,
            "seats": seats,
            "today": date.today().isoformat(),
        },
    )


@login_required(login_url="/login/")
def cancel_booking(request, pk):
    """Cancel a booking."""
    if request.user.role == "ADMIN" or request.user.is_superuser:
        return redirect("dashboard:index")
    booking = get_object_or_404(Booking, pk=pk, passenger=request.user)
    if booking.status == "CANCELLED":
        messages.warning(request, "Booking already cancelled.")
        return redirect("bookings:my_bookings")
    if request.method == "POST":
        booking.status = Booking.Status.CANCELLED
        booking.save()
        Notification.objects.create(
            user=request.user,
            title="Booking Cancelled",
            message=f"Your booking #{booking.id} has been cancelled.",
            notification_type=Notification.Type.CANCELLATION,
        )
        messages.success(request, "Booking cancelled.")
        return redirect("bookings:my_bookings")
    return render(request, "bookings/cancel_confirm.html", {"booking": booking})
