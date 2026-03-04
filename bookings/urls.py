from django.urls import path

from . import views

app_name = "bookings"

urlpatterns = [
    path("", views.my_bookings, name="my_bookings"),
    path(
        "book/<int:route_pk>/<int:vehicle_pk>/",
        views.book_seat,
        name="book_seat",
    ),
    path("cancel/<int:pk>/", views.cancel_booking, name="cancel"),
]
