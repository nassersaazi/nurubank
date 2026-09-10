import os

from django import template
from django.contrib.staticfiles import finders
from django.templatetags.static import static

register = template.Library()


@register.simple_tag
def static_v(path):
    """{% static %} plus a ?v=<mtime> cache buster.

    The dev server sends Last-Modified but no ETag and no Cache-Control, so
    browsers apply heuristic caching and can serve a stale app.css for hours
    after a rebuild -- which looks exactly like "the colours didn't change".
    The query string makes that impossible: a rebuild changes the URL.
    """
    url = static(path)
    found = finders.find(path)
    if not found:
        return url
    try:
        return f"{url}?v={int(os.path.getmtime(found))}"
    except OSError:
        return url
