from wagtail.test.utils import WagtailPageTestCase

from cms.models import HomePage, StandardPage
from cms.tests.helpers import make_home


class StandardPageTests(WagtailPageTestCase):
    def setUp(self):
        self.home = make_home()
        self.page = StandardPage(
            title="About Us",
            slug="about",
            intro="Lorem ipsum dolor sit amet, consectetur adipiscing elit.",
            body=[
                {"type": "rich_text", "value": "<p>Sed do eiusmod tempor incididunt.</p>"},
                {
                    "type": "accordion",
                    "value": [{"question": "Quid est?", "answer": "<p>Ut labore.</p>"}],
                },
            ],
        )
        self.home.add_child(instance=self.page)
        self.page.save_revision().publish()

    def test_can_be_created_under_home(self):
        self.assertCanCreateAt(HomePage, StandardPage)

    def test_can_nest_under_itself(self):
        self.assertCanCreateAt(StandardPage, StandardPage)

    def test_is_routable(self):
        self.assertPageIsRoutable(self.page)

    def test_renders_title_intro_and_body(self):
        response = self.client.get(self.page.url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "About Us")
        self.assertContains(response, "consectetur adipiscing elit")
        self.assertContains(response, "Sed do eiusmod tempor incididunt")
        self.assertContains(response, "Quid est?")

    def test_page_title_element_includes_the_brand(self):
        response = self.client.get(self.page.url)
        self.assertContains(response, "Nuru Microfinance Bank</title>")
