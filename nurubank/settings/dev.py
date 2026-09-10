import os

from .base import *  # noqa: F403

DEBUG = True

SECRET_KEY = "django-insecure-dev-only-not-a-secret"

ALLOWED_HOSTS = ["*"]


def _git_branch():
    """Current branch name, read straight from .git/HEAD -- no subprocess.

    Returns a short SHA when detached, and a constant when there is no git
    (CI checkouts, tarballs), so this never breaks the settings import.
    """
    try:
        ref = (BASE_DIR / ".git" / "HEAD").read_text().strip()  # noqa: F405
    except OSError:
        return "nogit"
    if ref.startswith("ref: refs/heads/"):
        # Slashes in branch names would create directories.
        return ref.removeprefix("ref: refs/heads/").replace("/", "-")
    return ref[:7] or "detached"


# One SQLite file per branch, so switching branches keeps its own content
# instead of forcing a re-seed. DATABASE_URL still wins when set.
if not os.environ.get("DATABASE_URL"):
    DATABASES["default"]["NAME"] = BASE_DIR / f"db.{_git_branch()}.sqlite3"  # noqa: F405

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
