from .base import *  # noqa: F403

DEBUG = True

SECRET_KEY = "django-insecure-dev-only-not-a-secret"

ALLOWED_HOSTS = ["*"]

MAILERS = {
    "default": {"BACKEND": "django.core.mail.backends.console.EmailBackend"},
}

# WhiteNoise serves from STATIC_ROOT, which only exists after collectstatic.
# The dev server serves static files itself, so it has no job here.
MIDDLEWARE.remove("whitenoise.middleware.WhiteNoiseMiddleware")  # noqa: F405

# Hashed static filenames are pointless in development and break {% static %}
# before the first collectstatic run.
STORAGES["staticfiles"]["BACKEND"] = (  # noqa: F405
    "django.contrib.staticfiles.storage.StaticFilesStorage"
)

try:
    from .local import *  # noqa: F403
except ImportError:
    pass
