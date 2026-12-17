from datetime import timedelta

from django.utils import timezone
from wagtail.test.utils import WagtailPageTestCase

from cms.models import CareersPage, HeroSlide, JobPage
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

    def test_shows_two_soonest_closing_open_jobs(self):
        titles = [j.title for j in self.response.context["open_jobs"]]
        self.assertEqual(titles, ["Lorem role 0", "Lorem role 1"])

    def test_jobs_feed_is_empty_when_the_index_page_is_missing(self):
        CareersPage.objects.all().delete()
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(list(response.context["open_jobs"]), [])
