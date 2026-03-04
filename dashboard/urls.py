from django.urls import path

from . import views

app_name = "dashboard"

urlpatterns = [
    path("login/", views.admin_login_view, name="login"),
    path("logout/", views.admin_logout_view, name="logout"),
    path("", views.dashboard_index, name="index"),
    path("routes/", views.routes_list, name="routes"),
    path("routes/add/", views.route_add, name="route_add"),
    path("routes/<int:pk>/edit/", views.route_edit, name="route_edit"),
    path("routes/<int:pk>/delete/", views.route_delete, name="route_delete"),
    path("vehicles/", views.vehicles_list, name="vehicles"),
    path("vehicles/add/", views.vehicle_add, name="vehicle_add"),
    path("vehicles/<int:pk>/edit/", views.vehicle_edit, name="vehicle_edit"),
    path("vehicles/<int:pk>/delete/", views.vehicle_delete, name="vehicle_delete"),
    path("bookings/", views.bookings_list, name="bookings"),
    path("passengers/", views.passengers_list, name="passengers"),
    path("messages/", views.contact_messages, name="messages"),
]
