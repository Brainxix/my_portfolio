from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Project",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=120)),
                ("description", models.TextField()),
                ("image", models.ImageField(blank=True, help_text="Screenshot or photo. Uploaded to Cloudinary when CLOUDINARY_URL is set.", upload_to="projects/")),
                ("tags", models.CharField(blank=True, help_text="Comma-separated, e.g. Django, Python, PostgreSQL", max_length=200)),
                ("is_web", models.BooleanField(default=False, verbose_name="Web App")),
                ("is_django", models.BooleanField(default=False, verbose_name="Django")),
                ("is_iot", models.BooleanField(default=False, verbose_name="IoT / Hardware")),
                ("github_url", models.URLField(blank=True, verbose_name="GitHub link")),
                ("live_url", models.URLField(blank=True, verbose_name="Live link")),
                ("order", models.PositiveIntegerField(default=0, help_text="Lower numbers show first.")),
                ("is_published", models.BooleanField(default=True, verbose_name="Show on site")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["order", "-created_at"]},
        ),
    ]
