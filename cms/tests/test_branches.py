from wagtail.test.utils import WagtailPageTestCase

from cms.models import Branch, BranchIndexPage
from cms.tests.helpers import make_home


class BranchTests(WagtailPageTestCase):
    def setUp(self):
        self.home = make_home()
        self.index = BranchIndexPage(
            title="Branches", slug="branches", intro="Lorem ipsum branches."
        )
        self.home.add_child(instance=self.index)
        self.index.branches.add(
            Branch(
                name="Ipsum Central",
                region="Central",
                address="Plot 1 Lorem Road",
                phone="+256 000 000 001",
                email="central@example.test",
                opening_hours="Mon-Fri 08:30-17:00",
            ),
            Branch(
                name="Dolor North",
                region="Northern",
                address="Plot 2 Ipsum Street",
                phone="+256 000 000 002",
                email="north@example.test",
                opening_hours="Mon-Fri 08:30-17:00",
            ),
            Branch(
                name="Amet West",
                region="Central",
                address="Plot 3 Dolor Avenue",
                phone="+256 000 000 003",
                email="west@example.test",
                opening_hours="Mon-Sat 09:00-16:00",
            ),
        )
        self.index.save()
        self.index.save_revision().publish()

    def test_index_is_routable(self):
        self.assertPageIsRoutable(self.index)

    def test_index_takes_no_child_pages(self):
        self.assertAllowedSubpageTypes(BranchIndexPage, set())

    def test_branches_are_grouped_by_region_in_name_order(self):
        response = self.client.get(self.index.url)
        regions = dict(response.context["regions"])
        self.assertEqual(sorted(regions), ["Central", "Northern"])
        self.assertEqual(
            [b.name for b in regions["Central"]], ["Ipsum Central", "Amet West"]
        )

    def test_every_branch_is_rendered_with_its_contact_details(self):
        response = self.client.get(self.index.url)
        for needle in [
            "Ipsum Central",
            "Dolor North",
            "Amet West",
            "Plot 1 Lorem Road",
            "central@example.test",
            "Mon-Sat 09:00-16:00",
        ]:
            self.assertContains(response, needle)

    def test_region_headings_are_rendered(self):
        response = self.client.get(self.index.url)
        self.assertContains(response, "Northern")
