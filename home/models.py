from django.db import models


class Project(models.Model):
    """A portfolio project, managed from the Django admin."""

    title = models.CharField(max_length=120)
    description = models.TextField()
    image = models.ImageField(
        upload_to="projects/",
        blank=True,
        help_text="Screenshot or photo. Uploaded to Cloudinary when CLOUDINARY_URL is set.",
    )
    tags = models.CharField(
        max_length=200,
        blank=True,
        help_text="Comma-separated, e.g. Django, Python, PostgreSQL",
    )

    # Categories used by the filter buttons (All / Web Apps / Django / IoT)
    is_web = models.BooleanField("Web App", default=False)
    is_django = models.BooleanField("Django", default=False)
    is_iot = models.BooleanField("IoT / Hardware", default=False)

    github_url = models.URLField("GitHub link", blank=True)
    live_url = models.URLField("Live link", blank=True)

    order = models.PositiveIntegerField(default=0, help_text="Lower numbers show first.")
    is_published = models.BooleanField("Show on site", default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "-created_at"]

    def __str__(self):
        return self.title

    @property
    def tag_list(self):
        return [t.strip() for t in self.tags.split(",") if t.strip()]

    @property
    def categories(self):
        """Space-separated value for the card's data-category attribute."""
        cats = []
        if self.is_web:
            cats.append("web")
        if self.is_django:
            cats.append("django")
        if self.is_iot:
            cats.append("iot")
        return " ".join(cats)
