from django.urls import path

from . import views

app_name = "accounts"

urlpatterns = [
    path("register/", views.passenger_register, name="register"),
    path("login/", views.passenger_login, name="login"),
    path("logout/", views.passenger_logout, name="logout"),
    path("profile/", views.passenger_profile, name="profile"),
]
