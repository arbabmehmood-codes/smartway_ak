from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import PassengerLoginForm, PassengerRegistrationForm


def passenger_register(request):
    """Passenger registration - creates user with PASSENGER role."""
    if request.user.is_authenticated:
        return redirect("core:home")
    if request.method == "POST":
        form = PassengerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("core:home")
    else:
        form = PassengerRegistrationForm()
    return render(request, "accounts/register.html", {"form": form})


def passenger_login(request):
    """Passenger login - only passengers can use this; admins use dashboard login."""
    if request.user.is_authenticated:
        if request.user.role == "ADMIN" or request.user.is_superuser:
            return redirect("dashboard:index")
        return redirect("core:home")
    if request.method == "POST":
        form = PassengerLoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                request,
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"],
            )
            if user:
                if user.role == "ADMIN" or user.is_superuser:
                    return render(
                        request,
                        "accounts/login.html",
                        {"form": form, "error": "Please use Admin Dashboard to login."},
                    )
                login(request, user)
                next_url = request.GET.get("next") or reverse("core:home")
                return redirect(next_url)
        return render(
            request,
            "accounts/login.html",
            {"form": form, "error": "Invalid username or password."},
        )
    return render(request, "accounts/login.html", {"form": PassengerLoginForm()})


def passenger_logout(request):
    logout(request)
    return redirect("core:home")


@login_required(login_url="/login/")
def passenger_profile(request):
    """Passenger profile - only for passengers."""
    if request.user.role == "ADMIN" or request.user.is_superuser:
        return redirect("dashboard:index")
    return render(request, "accounts/profile.html")
