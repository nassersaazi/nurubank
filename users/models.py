from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    # ponytail: intentionally empty. AUTH_USER_MODEL cannot be swapped once
    # content and permissions exist without a destructive migration, so the
    # knob is declared on day one and left unused.
    pass
