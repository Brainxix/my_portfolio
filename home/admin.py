from django.contrib import admin
from django.utils.html import format_html

from .models import Project

admin.site.site_header = "BRAINXIX Admin"
admin.site.site_title = "BRAINXIX Admin"
admin.site.index_title = "Manage your portfolio"


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("thumbnail", "title", "order", "is_published", "is_web", "is_django", "is_iot")
    list_display_links = ("thumbnail", "title")
    list_editable = ("order", "is_published")
    list_filter = ("is_published", "is_web", "is_django", "is_iot")
    search_fields = ("title", "description", "tags")
    readonly_fields = ("preview", "created_at")

    fieldsets = (
        (None, {"fields": ("title", "description", "tags")}),
        ("Image", {"fields": ("image", "preview")}),
        ("Categories (filter buttons)", {"fields": ("is_web", "is_django", "is_iot")}),
        ("Links", {"fields": ("github_url", "live_url")}),
        ("Display", {"fields": ("order", "is_published", "created_at")}),
    )

    @admin.display(description="")
    def thumbnail(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:40px;border-radius:4px;">', obj.image.url)
        return "—"

    @admin.display(description="Current image")
    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height:220px;border-radius:6px;">', obj.image.url)
        return "No image yet"
