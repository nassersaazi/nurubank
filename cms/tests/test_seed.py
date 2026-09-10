from django.core.management import call_command
from django.test import TestCase
from wagtail.models import Page, Site

from cms.models import (
    BranchIndexPage,
    ContactPage,
    HomePage,
    JobPage,
    NewsPage,
    ProductPage,
    StandardPage,
)
from cms.settings import FooterSettings, NavigationSettings


class SeedCommandTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_demo_content", "--fresh", verbosity=0)

    def test_builds_the_expected_tree(self):
        self.assertEqual(HomePage.objects.live().count(), 1)
        self.assertEqual(ProductPage.objects.live().count(), 6)
        self.assertEqual(NewsPage.objects.live().count(), 6)
        self.assertEqual(JobPage.objects.live().count(), 4)
        self.assertEqual(ContactPage.objects.live().count(), 1)
        self.assertEqual(BranchIndexPage.objects.first().branches.count(), 6)
        self.assertGreaterEqual(StandardPage.objects.live().count(), 6)

    def test_points_the_default_site_at_the_home_page(self):
        site = Site.objects.get(is_default_site=True)
        self.assertIsInstance(site.root_page.specific, HomePage)

    def test_populates_navigation_and_footer_settings(self):
        self.assertEqual(
            [b.value["label"] for b in NavigationSettings.objects.first().primary_nav],
            ["About Us", "Products", "News", "Careers", "Contact Us"],
        )
        self.assertTrue(FooterSettings.objects.first().about_text)

    def test_seeded_content_names_no_real_regulator(self):
        forbidden = [
            "Bank of Uganda",
            "Deposit Protection Fund",
            "URA",
            "Financial Intelligence Authority",
            "Salaam",
        ]
        haystack = (
            " ".join(f"{p.title} {p.search_description}" for p in Page.objects.all())
            + " "
            + (FooterSettings.objects.first().about_text or "")
        )
        for name in forbidden:
            self.assertNotIn(name, haystack)

    def test_is_idempotent_with_fresh(self):
        call_command("seed_demo_content", "--fresh", verbosity=0)
        self.assertEqual(HomePage.objects.live().count(), 1)


class WholeSiteSmokeTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_demo_content", "--fresh", verbosity=0)

    def test_every_live_page_returns_200(self):
        pages = Page.objects.live().public().exclude(depth=1)
        self.assertGreater(pages.count(), 25)
        for page in pages:
            url = page.get_url()
            if url is None:
                continue
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_no_page_emits_an_external_script_or_stylesheet(self):
        for page in Page.objects.live().public().exclude(depth=1):
            url = page.get_url()
            if url is None:
                continue
            body = self.client.get(url).content.decode()
            with self.subTest(url=url):
                self.assertNotIn('src="http', body)
                self.assertNotIn('href="http', body)
