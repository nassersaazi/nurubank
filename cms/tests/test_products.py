from wagtail.test.utils import WagtailPageTestCase

from cms.models import HomePage, ProductIndexPage, ProductPage
from cms.tests.helpers import make_home


class ProductTests(WagtailPageTestCase):
    def setUp(self):
        self.home = make_home()
        self.index = ProductIndexPage(
            title="Products", slug="products", intro="Lorem ipsum products."
        )
        self.home.add_child(instance=self.index)
        self.index.save_revision().publish()

        self.loan = self._add("SME Financing", "sme-financing")
        self.other = self._add("Asset Financing", "asset-financing")
        self.draft = self._add("Draft Product", "draft-product", live=False)

    def _add(self, title, slug, live=True):
        page = ProductPage(
            title=title,
            slug=slug,
            summary="Lorem ipsum dolor sit amet.",
            key_features=[{"type": "feature", "value": "Consectetur adipiscing elit"}],
            body=[{"type": "rich_text", "value": "<p>Sed do eiusmod.</p>"}],
            live=live,
        )
        self.index.add_child(instance=page)
        if live:
            page.save_revision().publish()
        return page

    def test_product_may_only_live_under_an_index(self):
        self.assertCanCreateAt(ProductIndexPage, ProductPage)
        self.assertCanNotCreateAt(HomePage, ProductPage)

    def test_index_allows_only_product_children(self):
        self.assertAllowedSubpageTypes(ProductIndexPage, {ProductPage})

    def test_index_lists_only_live_products(self):
        response = self.client.get(self.index.url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "SME Financing")
        self.assertContains(response, "Asset Financing")
        self.assertNotContains(response, "Draft Product")

    def test_product_page_renders_summary_features_and_body(self):
        response = self.client.get(self.loan.url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Lorem ipsum dolor sit amet.")
        self.assertContains(response, "Consectetur adipiscing elit")
        self.assertContains(response, "Sed do eiusmod.")

    def test_product_page_links_back_to_its_index(self):
        response = self.client.get(self.loan.url)
        self.assertContains(response, self.index.url)
