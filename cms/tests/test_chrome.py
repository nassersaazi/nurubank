from django.test import TestCase

from cms.settings import FooterSettings, NavigationSettings
from cms.tests.helpers import make_home


class ChromeTests(TestCase):
    def setUp(self):
        self.home = make_home()
        NavigationSettings.objects.create(
            primary_nav=[
                {
                    "type": "item",
                    "value": {
                        "label": "About Us",
                        "page": self.home.pk,
                        "url": "",
                        "children": [],
                    },
                },
                {
                    "type": "item",
                    "value": {
                        "label": "Services",
                        "page": None,
                        "url": "",
                        "children": [
                            {
                                "label": "Mobile Banking",
                                "page": None,
                                "url": "https://example.test/mb",
                            }
                        ],
                    },
                },
            ],
            utility_nav=[
                {
                    "type": "item",
                    "value": {
                        "label": "Online Banking",
                        "page": None,
                        "url": "https://example.test/ib",
                        "children": [],
                    },
                }
            ],
        )
        FooterSettings.objects.create(
            about_text="Lorem ipsum dolor sit amet, consectetur adipiscing elit.",
            address="Plot 1 Lorem Road, Ipsum",
            phone="+256 000 000 000",
            email="hello@example.test",
        )
        self.response = self.client.get("/")

    def test_primary_nav_labels_are_rendered(self):
        self.assertContains(self.response, "About Us")
        self.assertContains(self.response, "Services")

    def test_dropdown_children_are_rendered(self):
        self.assertContains(self.response, "Mobile Banking")

    def test_dropdown_trigger_is_an_accessible_button(self):
        self.assertContains(self.response, "aria-expanded")
        self.assertContains(self.response, 'aria-controls="submenu-')

    def test_utility_nav_is_rendered(self):
        self.assertContains(self.response, "https://example.test/ib")

    def test_nav_is_wrapped_in_a_labelled_landmark(self):
        self.assertContains(self.response, 'aria-label="Primary"')

    def test_footer_shows_contact_details(self):
        self.assertContains(self.response, "Plot 1 Lorem Road, Ipsum")
        self.assertContains(self.response, "+256 000 000 000")
        self.assertContains(self.response, "hello@example.test")

    def test_footer_still_carries_the_demo_disclaimer(self):
        self.assertContains(self.response, "fictional institution")
