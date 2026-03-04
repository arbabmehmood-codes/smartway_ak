from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect


def admin_required(view_func):
    """Decorator that requires user to be Admin or superuser."""

    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("dashboard:login")
        if not (request.user.role == "ADMIN" or request.user.is_superuser):
            return redirect("dashboard:login")
        return view_func(request, *args, **kwargs)

    return wrapper
