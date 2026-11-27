from django.core.management.base import BaseCommand
from django.db import transaction

from home.models import (
    Experience,
    PhoneNumber,
    Project,
    ProjectCategory,
    SiteProfile,
    Skill,
    SkillCategory,
    SocialLink,
)

GITHUB = "https://github.com/Brainxix"

CATEGORIES = [
    ("web", "Web Apps"),
    ("django", "Django"),
    ("iot", "IoT / Hardware"),
]

PROJECTS = [
    {
        "title": "Smart Extension Box",
        "description": (
            "An IoT-powered smart extension box developed using ESP32, PZEM-004T, "
            "and Blynk to monitor electrical parameters in real time while allowing "
            "remote control of connected appliances."
        ),
        "tags": "ESP32, Blynk, PZEM-004T, IoT",
        "categories": ["iot"],
        "static_image": "images/smartext.png",
        "github_url": GITHUB,
        "live_url": "",
    },
    {
        "title": "Task Management App",
        "description": (
            "A full featured Django task management application with secure "
            "authentication, user profiles, task categorization, reminders, and "
            "progress tracking to improve productivity."
        ),
        "tags": "Django, Python, SQLite, Bootstrap",
        "categories": ["web", "django"],
        "static_image": "images/todopic.png",
        "github_url": GITHUB,
        "live_url": "",
    },
    {
        "title": "Library Management System",
        "description": (
            "A Django and PostgreSQL powered library management system that "
            "simplifies book cataloging, member registration, borrowing, returns, "
            "and administrative operations."
        ),
        "tags": "Django, PostgreSQL, Python, Bootstrap",
        "categories": ["web", "django"],
        "static_image": "images/mgtpic.png",
        "github_url": "",
        "live_url": "https://library-mgt-sys-z96g.onrender.com/",
    },
    {
        "title": "RSA Equity Contribution Calculator",
        "description": (
            "A mortgage equity calculator built for Mayfresh Mortgage Bank that "
            "computes equity contribution, property amount, loan facility, monthly "
            "repayment, and processing fees from a customer's RSA balance, with a "
            "live results breakdown and copyable figures."
        ),
        "tags": "React, Vite, JavaScript, Vercel",
        "categories": ["web"],
        "static_image": "images/image.png",
        "github_url": "",
        "live_url": "https://rsaequitycalculator.com",
    },
]

SKILLS = [
    ("Languages", "fa-solid fa-code", ["Python", "JavaScript", "SQL"]),
    (
        "Frameworks & Libraries",
        "fa-solid fa-cubes",
        ["Django", "Django REST Framework", "React (Learning)"],
    ),
    (
        "Web Technologies",
        "fa-solid fa-globe",
        ["HTML5", "CSS3", "Bootstrap", "REST APIs"],
    ),
    ("Databases", "fa-solid fa-database", ["PostgreSQL", "SQLite"]),
    (
        "Tools & Platforms",
        "fa-solid fa-screwdriver-wrench",
        ["Git", "GitHub", "VS Code", "Linux", "Postman"],
    ),
    (
        "Engineering & IoT",
        "fa-solid fa-microchip",
        ["Embedded Systems", "ESP32", "IoT Development", "Circuit Design"],
    ),
    (
        "Professional Skills",
        "fa-solid fa-user-check",
        ["Problem Solving", "Team Collaboration", "Leadership", "Technical Writing"],
    ),
]

EXPERIENCES = [
    {
        "date_label": "2024",
        "title": "Industrial Trainee (SIWES)",
        "organisation": "Works and Services Department, University of Port Harcourt",
        "description": (
            "Completed the Student Industrial Work Experience Scheme (SIWES), where "
            "I gained practical experience in electrical installation, preventive "
            "maintenance, equipment troubleshooting, and power distribution systems. "
            "Working alongside experienced engineers strengthened my technical "
            "skills, teamwork, and problem solving ability."
        ),
    },
    {
        "date_label": "2026",
        "title": "Python Enterprise Trainee",
        "organisation": "Abia TechRise Programme",
        "description": (
            "Participated in an intensive software development programme focused on "
            "Python, backend development, version control, databases, and "
            "collaborative software engineering. Developed practical applications "
            "while strengthening my understanding of modern development workflows "
            "and best practices."
        ),
    },
    {
        "date_label": "Present",
        "title": "Backend Developer",
        "organisation": "Personal & Academic Projects",
        "description": (
            "Building backend applications using Python and Django while designing "
            "relational databases with PostgreSQL. My projects include task "
            "management systems, library management applications, and an "
            "IoT-based Smart Extension Box that combines embedded systems with "
            "software development."
        ),
    },
]

SOCIALS = [
    ("GitHub", GITHUB, "fa-brands fa-github", True),
    (
        "LinkedIn",
        "https://www.linkedin.com/in/chibuoke-ezegbu-a5b259237",
        "fa-brands fa-linkedin",
        True,
    ),
    ("X (Twitter)", "https://x.com/Brainxix", "fa-brands fa-x-twitter", False),
    (
        "Facebook",
        "https://web.facebook.com/profile.php?id=61583801423434",
        "fa-brands fa-facebook-f",
        False,
    ),
]

PHONES = ["+234 811 650 8239", "+234 816 586 7855", "+234 818 818 6475"]


class Command(BaseCommand):
    help = (
        "Load the portfolio content that used to be hardcoded in the templates. "
        "Safe to run more than once: it does nothing if the site profile already exists."
    )

    @transaction.atomic
    def handle(self, *args, **options):
        if SiteProfile.objects.exists():
            self.stdout.write("Portfolio content already exists - nothing to do.")
            return

        SiteProfile.objects.create()

        categories = {}
        for order, (slug, name) in enumerate(CATEGORIES, start=1):
            categories[slug] = ProjectCategory.objects.create(name=name, slug=slug, order=order)

        for order, data in enumerate(PROJECTS, start=1):
            data = dict(data)
            slugs = data.pop("categories")
            project = Project.objects.create(order=order, **data)
            project.categories.set([categories[slug] for slug in slugs])

        for order, (name, icon_class, items) in enumerate(SKILLS, start=1):
            category = SkillCategory.objects.create(name=name, icon_class=icon_class, order=order)
            for item_order, item in enumerate(items, start=1):
                Skill.objects.create(category=category, name=item, order=item_order)

        for order, data in enumerate(EXPERIENCES, start=1):
            Experience.objects.create(order=order, **data)

        for order, (label, url, icon_class, show_in_hero) in enumerate(SOCIALS, start=1):
            SocialLink.objects.create(
                label=label,
                url=url,
                icon_class=icon_class,
                show_in_hero=show_in_hero,
                order=order,
            )

        for order, number in enumerate(PHONES, start=1):
            PhoneNumber.objects.create(number=number, order=order)

        self.stdout.write(self.style.SUCCESS("Portfolio content loaded."))
