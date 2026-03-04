# Generated manually - Sample routes for Kashmir, Pakistan

from django.db import migrations


def add_kashmir_routes(apps, schema_editor):
    Route = apps.get_model("routes", "Route")
    from datetime import time

    routes = [
        {"departure_point": "Rawalakot", "arrival_point": "Bagh", "departure_time": time(7, 0), "arrival_time": time(9, 30), "fare": 250},
        {"departure_point": "Bagh", "arrival_point": "Rawalakot", "departure_time": time(10, 0), "arrival_time": time(12, 30), "fare": 250},
        {"departure_point": "Rawalakot", "arrival_point": "Muzaffarabad", "departure_time": time(6, 30), "arrival_time": time(9, 0), "fare": 350},
        {"departure_point": "Muzaffarabad", "arrival_point": "Rawalakot", "departure_time": time(14, 0), "arrival_time": time(16, 30), "fare": 350},
        {"departure_point": "Muzaffarabad", "arrival_point": "Islamabad", "departure_time": time(8, 0), "arrival_time": time(11, 0), "fare": 500},
        {"departure_point": "Islamabad", "arrival_point": "Muzaffarabad", "departure_time": time(13, 0), "arrival_time": time(16, 0), "fare": 500},
        {"departure_point": "Rawalakot", "arrival_point": "Islamabad", "departure_time": time(5, 30), "arrival_time": time(10, 0), "fare": 600},
        {"departure_point": "Islamabad", "arrival_point": "Rawalakot", "departure_time": time(15, 0), "arrival_time": time(19, 30), "fare": 600},
        {"departure_point": "Mirpur", "arrival_point": "Kotli", "departure_time": time(7, 30), "arrival_time": time(9, 30), "fare": 200},
        {"departure_point": "Kotli", "arrival_point": "Mirpur", "departure_time": time(11, 0), "arrival_time": time(13, 0), "fare": 200},
        {"departure_point": "Bagh", "arrival_point": "Muzaffarabad", "departure_time": time(8, 0), "arrival_time": time(10, 30), "fare": 300},
        {"departure_point": "Muzaffarabad", "arrival_point": "Bagh", "departure_time": time(15, 0), "arrival_time": time(17, 30), "fare": 300},
        {"departure_point": "Mirpur", "arrival_point": "Islamabad", "departure_time": time(6, 0), "arrival_time": time(9, 0), "fare": 450},
        {"departure_point": "Islamabad", "arrival_point": "Mirpur", "departure_time": time(14, 0), "arrival_time": time(17, 0), "fare": 450},
        {"departure_point": "Kotli", "arrival_point": "Rawalakot", "departure_time": time(9, 0), "arrival_time": time(12, 0), "fare": 400},
        {"departure_point": "Rawalakot", "arrival_point": "Kotli", "departure_time": time(13, 0), "arrival_time": time(16, 0), "fare": 400},
    ]
    for r in routes:
        r["name"] = f"{r['departure_point']} → {r['arrival_point']}"
        Route.objects.create(**r)


def remove_kashmir_routes(apps, schema_editor):
    Route = apps.get_model("routes", "Route")
    Route.objects.filter(
        departure_point__in=["Rawalakot", "Bagh", "Muzaffarabad", "Islamabad", "Mirpur", "Kotli"],
        arrival_point__in=["Rawalakot", "Bagh", "Muzaffarabad", "Islamabad", "Mirpur", "Kotli"],
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("routes", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(add_kashmir_routes, remove_kashmir_routes),
    ]
