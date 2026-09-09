from django.db import models
from wagtail import blocks
from wagtail.admin.panels import FieldPanel
from wagtail.fields import StreamField
from wagtail.models import Page
from wagtail.search import index

from cms.blocks import ContentStreamBlock


class ProductPage(Page):
    """One product, financing option, or digital service.

    ponytail: accounts, financing and services differ only in which heading
    they list under. That is a field, not three page models.
    """

    CATEGORY_CHOICES = [
        ("accounts", "Accounts"),
        ("financing", "Financing"),
        ("services", "Digital services"),
    ]

    template = "cms/product_page.html"
    parent_page_types = ["cms.ProductIndexPage"]
    subpage_types = []

    category = models.CharField(
        max_length=20, choices=CATEGORY_CHOICES, default="accounts"
    )
    summary = models.TextField(
        max_length=400, help_text="One or two sentences for listings."
    )
    icon_image = models.ForeignKey(
        "cms.CustomImage",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    key_features = StreamField(
        [("feature", blocks.CharBlock(max_length=160))],
        blank=True,
        help_text="Short bullet points shown above the body.",
    )
    body = StreamField(ContentStreamBlock(), blank=True)

    content_panels = Page.content_panels + [
        FieldPanel("category"),
        FieldPanel("summary"),
        FieldPanel("icon_image"),
        FieldPanel("key_features"),
        FieldPanel("body"),
    ]

    search_fields = Page.search_fields + [
        index.SearchField("summary"),
        index.SearchField("body"),
        index.FilterField("category"),
    ]

    class Meta:
        verbose_name = "Product or service"


class ProductIndexPage(Page):
    template = "cms/product_index_page.html"
    parent_page_types = ["cms.HomePage"]
    subpage_types = ["cms.ProductPage"]

    intro = models.TextField(blank=True, max_length=400)

    content_panels = Page.content_panels + [FieldPanel("intro")]

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)
        products = ProductPage.objects.child_of(self).live().order_by("path")
        context["products"] = products
        context["categories"] = [
            (value, label, [p for p in products if p.category == value])
            for value, label in ProductPage.CATEGORY_CHOICES
        ]
        return context

    class Meta:
        verbose_name = "Product index"
