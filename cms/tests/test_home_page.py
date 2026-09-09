from wagtail.test.utils import WagtailPageTestCase

from cms.models import HomePage
from cms.tests.helpers import make_home


class HomePageTests(WagtailPageTestCase):
    def setUp(self):
        self.home = make_home()

    def test_home_page_is_routable(self):
        self.assertPageIsRoutable(self.home)

    def test_root_url_returns_the_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "cms/home_page.html")
        self.assertTemplateUsed(response, "base.html")

    def test_intro_is_rendered(self):
        response = self.client.get("/")
        self.assertContains(response, "Lorem ipsum dolor sit amet.")

    def test_only_one_home_page_may_exist_at_the_root(self):
        self.assertEqual(HomePage.max_count, 1)
