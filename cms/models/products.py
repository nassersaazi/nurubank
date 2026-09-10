from django.db import models
from wagtail import blocks
from wagtail.admin.panels import FieldPanel
from wagtail.fields import StreamField
from wagtail.models import Page
from wagtail.search import index

from cms.blocks import ContentStreamBlock


class ProductPage(Page):
    """One financing product."""

    template = "cms/product_page.html"
    parent_page_types = ["cms.ProductIndexPage"]
    subpage_types = []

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
        FieldPanel("summary"),
        FieldPanel("icon_image"),
        FieldPanel("key_features"),
        FieldPanel("body"),
    ]

    search_fields = Page.search_fields + [
        index.SearchField("summary"),
        index.SearchField("body"),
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
        context["products"] = ProductPage.objects.child_of(self).live().order_by("path")
        return context

    class Meta:
        verbose_name = "Product index"
