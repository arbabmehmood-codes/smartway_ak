from django.contrib import messages
from django.shortcuts import redirect, render

from routes.models import Route

from .forms import ContactForm


def home(request):
    """Home page with featured routes."""
    routes = Route.objects.filter(is_active=True).order_by("departure_time")[:6]
    return render(request, "core/home.html", {"routes": routes})


def about_us(request):
    """About Us page."""
    return render(request, "core/about_us.html")


def contact_us(request):
    """Contact Us page with form."""
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you! Your message has been sent. We'll get back to you soon.")
            return redirect("core:contact")
    else:
        form = ContactForm()
    return render(request, "core/contact_us.html", {"form": form})


def faq(request):
    """FAQ page."""
    return render(request, "core/faq.html")


def terms(request):
    """Terms & Conditions page."""
    return render(request, "core/terms.html")


def privacy(request):
    """Privacy Policy page."""
    return render(request, "core/privacy.html")


def services(request):
    """Services page."""
    return render(request, "core/services.html")
