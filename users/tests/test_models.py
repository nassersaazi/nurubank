from django.contrib.auth import get_user_model
from django.test import TestCase


class CustomUserModelTests(TestCase):
    def test_project_uses_its_own_user_model(self):
        self.assertEqual(get_user_model()._meta.label, "users.User")

    def test_user_can_be_created(self):
        user = get_user_model().objects.create_user(
            username="editor", email="editor@example.test", password="pw-not-secret"
        )
        self.assertTrue(user.check_password("pw-not-secret"))
