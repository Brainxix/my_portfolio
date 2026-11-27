"""
One-time import of the 4 projects that used to be hard-coded in projects.html.

    python manage.py seed_projects

Safe to run more than once: projects that already exist (same title) are skipped.
Images are uploaded through the active storage (Cloudinary when CLOUDINARY_URL is set).
"""
from pathlib import Path

from django.core.files import File
from django.core.management.base import BaseCommand

from home.models import Project

IMAGES = Path(__file__).resolve().parents[2] / "static" / "images"

PROJECTS = [
    dict(
        title="Smart Extension Box",
        description=(
            "An IoT-powered smart extension box developed using ESP32, PZEM-004T, and Blynk "
            "to monitor electrical parameters in real time while allowing remote control of "
            "connected appliances."
        ),
        tags="ESP32, Blynk, PZEM-004T, IoT",
        is_iot=True,
        github_url="https://github.com/Brainxix",
        image="smartext.png",
    ),
    dict(
        title="Task Management App",
        description=(
            "A full featured Django task management application with secure authentication, "
            "user profiles, task categorization, reminders, and progress tracking to improve productivity."
        ),
        tags="Django, Python, SQLite, Bootstrap",
        is_web=True,
        is_django=True,
        github_url="https://github.com/Brainxix",
        image="todopic.png",
    ),
    dict(
        title="Library Management System",
        description=(
            "A Django and PostgreSQL powered library management system that simplifies book "
            "cataloging, member registration, borrowing, returns, and administrative operations."
        ),
        tags="Django, PostgreSQL, Python, Bootstrap",
        is_web=True,
        is_django=True,
        live_url="https://library-mgt-sys-z96g.onrender.com/",
        image="mgtpic.png",
    ),
    dict(
        title="RSA Equity Contribution Calculator",
        description=(
            "A mortgage equity calculator built for Mayfresh Mortgage Bank that computes equity "
            "contribution, property amount, loan facility, monthly repayment, and processing fees "
            "from a customer's RSA balance, with a live results breakdown and copyable figures."
        ),
        tags="React, Vite, JavaScript, Vercel",
        is_web=True,
        live_url="https://rsaequitycalculator.com",
        image="image.png",
    ),
]


class Command(BaseCommand):
    help = "Import the original hard-coded projects into the database."

    def handle(self, *args, **options):
        for order, data in enumerate(PROJECTS, start=1):
            data = dict(data)
            image_name = data.pop("image")
            if Project.objects.filter(title=data["title"]).exists():
                self.stdout.write(f"skip  {data['title']} (already exists)")
                continue
            project = Project(order=order, **data)
            image_path = IMAGES / image_name
            if image_path.exists():
                with image_path.open("rb") as f:
                    project.image.save(image_name, File(f), save=False)
            project.save()
            self.stdout.write(self.style.SUCCESS(f"added {project.title}"))
