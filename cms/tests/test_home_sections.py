from datetime import date, timedelta

from django.utils import timezone
from wagtail.test.utils import WagtailPageTestCase

from cms.models import CareersPage, HeroSlide, JobPage, NewsIndexPage, NewsPage
from cms.tests.helpers import make_home


class HomeSectionTests(WagtailPageTestCase):
    def setUp(self):
        self.home = make_home()
        self.home.body = [
            {"type": "stats", "value": [{"value": "24", "label": "Lorem branches"}]}
        ]
        self.home.hero_slides.add(
            HeroSlide(
                heading="Lorem ipsum dolor",
                text="Sit amet.",
                cta_label="Open an account",
                cta_url="https://example.test/a",
            ),
            HeroSlide(
                heading="Consectetur adipiscing",
                text="Elit sed.",
                cta_label="Find a branch",
                cta_url="https://example.test/b",
            ),
        )
        self.home.save()
        self.home.save_revision().publish()

        news = NewsIndexPage(title="News", slug="news")
        self.home.add_child(instance=news)
        news.save_revision().publish()
        for i in range(5):
            article = NewsPage(
                title=f"Lorem article {i}",
                slug=f"lorem-article-{i}",
                date=date(2026, 1, 1) + timedelta(days=i),
                summary="Dolor sit amet.",
            )
            news.add_child(instance=article)
            article.save_revision().publish()

        careers = CareersPage(title="Careers", slug="careers")
        self.home.add_child(instance=careers)
        careers.save_revision().publish()
        for i in range(4):
            job = JobPage(
                title=f"Lorem role {i}",
                slug=f"lorem-role-{i}",
                location="Ipsum City",
                employment_type="full_time",
                closing_date=timezone.localdate() + timedelta(days=i + 1),
                summary="Dolor sit amet.",
            )
            careers.add_child(instance=job)
            job.save_revision().publish()

        self.response = self.client.get("/")

    def test_hero_is_announced_as_a_carousel(self):
        self.assertContains(self.response, 'aria-roledescription="carousel"')
        self.assertContains(self.response, 'aria-roledescription="slide"')

    def test_every_slide_is_rendered_with_its_cta(self):
        self.assertContains(self.response, "Lorem ipsum dolor")
        self.assertContains(self.response, "Consectetur adipiscing")
        self.assertContains(self.response, "Open an account")
        self.assertContains(self.response, "Find a branch")

    def test_slide_controls_are_labelled_buttons(self):
        self.assertContains(self.response, "Go to slide 1")
        self.assertContains(self.response, "Go to slide 2")

    def test_body_stream_is_rendered(self):
        self.assertContains(self.response, "Lorem branches")

    def test_shows_the_three_newest_articles(self):
        titles = [a.title for a in self.response.context["latest_news"]]
        self.assertEqual(titles, ["Lorem article 4", "Lorem article 3", "Lorem article 2"])

    def test_shows_two_soonest_closing_open_jobs(self):
        titles = [j.title for j in self.response.context["open_jobs"]]
        self.assertEqual(titles, ["Lorem role 0", "Lorem role 1"])

    def test_feeds_are_empty_when_the_index_pages_are_missing(self):
        NewsIndexPage.objects.all().delete()
        CareersPage.objects.all().delete()
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(list(response.context["latest_news"]), [])
        self.assertEqual(list(response.context["open_jobs"]), [])
