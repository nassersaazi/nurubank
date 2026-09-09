from datetime import date, timedelta

from wagtail.test.utils import WagtailPageTestCase

from cms.models import HomePage, NewsIndexPage, NewsPage
from cms.tests.helpers import make_home


class NewsTests(WagtailPageTestCase):
    def setUp(self):
        self.home = make_home()
        self.index = NewsIndexPage(title="News", slug="news", intro="Lorem ipsum news.")
        self.home.add_child(instance=self.index)
        self.index.save_revision().publish()
        self.articles = [self._add(i) for i in range(12)]

    def _add(self, i):
        page = NewsPage(
            title=f"Lorem article {i}",
            slug=f"lorem-article-{i}",
            date=date(2026, 1, 1) + timedelta(days=i),
            summary="Consectetur adipiscing elit.",
            body=[{"type": "rich_text", "value": f"<p>Body of article {i}.</p>"}],
        )
        self.index.add_child(instance=page)
        page.save_revision().publish()
        return page

    def test_news_page_only_lives_under_the_index(self):
        self.assertCanCreateAt(NewsIndexPage, NewsPage)
        self.assertCanNotCreateAt(HomePage, NewsPage)

    def test_index_shows_newest_first(self):
        response = self.client.get(self.index.url)
        titles = [a.title for a in response.context["articles"]]
        self.assertEqual(titles[0], "Lorem article 11")

    def test_index_paginates_at_nine_per_page(self):
        response = self.client.get(self.index.url)
        self.assertEqual(len(response.context["articles"]), 9)
        self.assertTrue(response.context["articles"].has_next())

    def test_second_page_holds_the_remainder(self):
        response = self.client.get(self.index.url, {"page": 2})
        self.assertEqual(len(response.context["articles"]), 3)

    def test_out_of_range_page_falls_back_to_the_last_page(self):
        response = self.client.get(self.index.url, {"page": 99})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["articles"].number, 2)

    def test_non_numeric_page_falls_back_to_the_first_page(self):
        response = self.client.get(self.index.url, {"page": "banana"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["articles"].number, 1)

    def test_article_renders_body_and_a_machine_readable_date(self):
        article = self.articles[0]
        response = self.client.get(article.url)
        self.assertContains(response, "Body of article 0.")
        self.assertContains(response, '<time datetime="2026-01-01"')
