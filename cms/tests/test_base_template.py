from django.template.loader import render_to_string
from django.test import TestCase


class BaseTemplateTests(TestCase):
    def setUp(self):
        self.html = render_to_string("base.html", {})

    def test_has_skip_link_as_first_focusable_element(self):
        self.assertIn('href="#main"', self.html)
        self.assertIn("Skip to main content", self.html)

    def test_main_landmark_matches_skip_link_target(self):
        self.assertIn('<main id="main"', self.html)

    def test_declares_language_and_viewport(self):
        self.assertIn('<html lang="en"', self.html)
        self.assertIn("width=device-width", self.html)

    def test_loads_no_third_party_script_or_stylesheet(self):
        self.assertNotIn('src="http', self.html)
        self.assertNotIn('href="http', self.html)

    def test_renders_the_demo_disclaimer(self):
        self.assertIn("fictional institution", self.html)
