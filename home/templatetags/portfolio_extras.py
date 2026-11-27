from django import template
from django.templatetags.static import static

register = template.Library()


@register.simple_tag
def static_or_blank(path):
    """Like {% static %}, but returns "" instead of crashing the page.

    With the production static-files storage, asking for a file that does not
    exist raises an error. A typo in the admin should never take the whole
    homepage down, so we swallow it here and the template simply skips the image.
    """
    try:
        return static(path)
    except ValueError:
        return ""
