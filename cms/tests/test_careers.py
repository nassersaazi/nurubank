from datetime import timedelta

from django.utils import timezone
from wagtail.test.utils import WagtailPageTestCase

from cms.models import CareersPage, HomePage, JobPage
from cms.tests.helpers import make_home


class CareersTests(WagtailPageTestCase):
    def setUp(self):
        self.home = make_home()
        self.careers = CareersPage(
            title="Careers", slug="careers", intro="Lorem ipsum jobs."
        )
        self.home.add_child(instance=self.careers)
        self.careers.save_revision().publish()

        today = timezone.localdate()
        self.open_soon = self._add(
            "Branch Officer", "branch-officer", today + timedelta(days=3)
        )
        self.open_later = self._add(
            "Credit Analyst", "credit-analyst", today + timedelta(days=30)
        )
        self.closed = self._add("Old Role", "old-role", today - timedelta(days=1))

    def _add(self, title, slug, closing_date):
        page = JobPage(
            title=title,
            slug=slug,
            location="Ipsum City",
            employment_type="full_time",
            closing_date=closing_date,
            summary="Lorem ipsum dolor sit amet.",
            body=[{"type": "rich_text", "value": "<p>Sed do eiusmod.</p>"}],
        )
        self.careers.add_child(instance=page)
        page.save_revision().publish()
        return page

    def test_job_only_lives_under_careers(self):
        self.assertCanCreateAt(CareersPage, JobPage)
        self.assertCanNotCreateAt(HomePage, JobPage)

    def test_is_open_is_true_up_to_and_including_the_closing_date(self):
        job = JobPage(closing_date=timezone.localdate())
        self.assertTrue(job.is_open)

    def test_is_open_is_false_the_day_after_closing(self):
        job = JobPage(closing_date=timezone.localdate() - timedelta(days=1))
        self.assertFalse(job.is_open)

    def test_listing_excludes_closed_jobs(self):
        response = self.client.get(self.careers.url)
        self.assertContains(response, "Branch Officer")
        self.assertContains(response, "Credit Analyst")
        self.assertNotContains(response, "Old Role")

    def test_listing_orders_by_soonest_closing_date(self):
        response = self.client.get(self.careers.url)
        self.assertEqual(
            [j.title for j in response.context["jobs"]],
            ["Branch Officer", "Credit Analyst"],
        )

    def test_a_closed_job_still_serves_but_says_so(self):
        response = self.client.get(self.closed.url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "no longer accepting applications")

    def test_open_job_shows_its_closing_date_machine_readably(self):
        response = self.client.get(self.open_soon.url)
        self.assertContains(
            response, f'datetime="{self.open_soon.closing_date:%Y-%m-%d}"'
        )
