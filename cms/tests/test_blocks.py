from django.test import TestCase
from wagtail.blocks.struct_block import StructBlockValidationError

from cms import blocks
from cms.tests.helpers import make_home


class LinkBlockTests(TestCase):
    def test_page_link_renders_the_page_url(self):
        home = make_home()
        block = blocks.LinkBlock()
        value = block.to_python({"label": "About", "page": home.pk, "url": ""})
        self.assertIn(home.url, block.render(value))
        self.assertIn("About", block.render(value))

    def test_external_url_is_used_when_no_page_is_chosen(self):
        block = blocks.LinkBlock()
        value = block.to_python(
            {"label": "Online Banking", "page": None, "url": "https://example.test/ib"}
        )
        self.assertIn("https://example.test/ib", block.render(value))

    def test_link_with_neither_page_nor_url_is_rejected(self):
        block = blocks.LinkBlock()
        with self.assertRaises(StructBlockValidationError):
            block.clean(block.to_python({"label": "Nowhere", "page": None, "url": ""}))


class ContentStreamBlockTests(TestCase):
    def setUp(self):
        self.block = blocks.ContentStreamBlock()

    def test_declares_the_agreed_child_blocks(self):
        self.assertEqual(
            set(self.block.child_blocks),
            {
                "rich_text",
                "image",
                "cta",
                "card_grid",
                "stats",
                "accordion",
                "gallery",
                "documents",
                "table",
            },
        )

    def test_accordion_renders_a_details_element_per_item(self):
        value = self.block.to_python(
            [
                {
                    "type": "accordion",
                    "value": [
                        {"question": "Quid est lorem?", "answer": "<p>Ipsum dolor.</p>"},
                        {"question": "Quid est ipsum?", "answer": "<p>Sit amet.</p>"},
                    ],
                }
            ]
        )
        html = self.block.render(value)
        self.assertEqual(html.count("<details"), 2)
        self.assertIn("Quid est lorem?", html)

    def test_stats_block_renders_each_value_and_label(self):
        value = self.block.to_python(
            [
                {
                    "type": "stats",
                    "value": [
                        {"value": "24", "label": "Lorem branches"},
                        {"value": "180k", "label": "Ipsum members"},
                    ],
                }
            ]
        )
        html = self.block.render(value)
        self.assertIn("24", html)
        self.assertIn("Ipsum members", html)

    def test_cta_renders_a_primary_button(self):
        value = self.block.to_python(
            [
                {
                    "type": "cta",
                    "value": {
                        "heading": "Lorem ipsum dolor",
                        "text": "Consectetur adipiscing elit.",
                        "link": {
                            "label": "Open an account",
                            "url": "https://example.test/x",
                        },
                    },
                }
            ]
        )
        html = self.block.render(value)
        self.assertIn("btn-primary", html)
        self.assertIn("Open an account", html)


class MenuItemBlockTests(TestCase):
    def test_children_are_limited_to_one_level(self):
        child = blocks.MenuItemBlock().child_blocks["children"].child_block
        self.assertNotIn("children", child.child_blocks)
