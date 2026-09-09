from django.db import models
from modelcluster.fields import ParentalKey
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel
from wagtail.fields import StreamField
from wagtail.models import Orderable, Page

from cms.blocks import ContentStreamBlock


class Branch(Orderable):
    page = ParentalKey(
        "cms.BranchIndexPage", on_delete=models.CASCADE, related_name="branches"
    )

    name = models.CharField(max_length=120)
    region = models.CharField(
        max_length=60, help_text="Used to group branches on the page."
    )
    address = models.CharField(max_length=255)
    phone = models.CharField(max_length=64, blank=True)
    email = models.EmailField(blank=True)
    opening_hours = models.CharField(max_length=120, blank=True)

    panels = [
        FieldPanel("name"),
        FieldPanel("region"),
        FieldPanel("address"),
        MultiFieldPanel(
            [FieldPanel("phone"), FieldPanel("email"), FieldPanel("opening_hours")],
            heading="Contact",
        ),
    ]

    def __str__(self):
        return self.name


class BranchIndexPage(Page):
    template = "cms/branch_index_page.html"
    parent_page_types = ["cms.HomePage"]
    subpage_types = []
    max_count = 1

    intro = models.TextField(blank=True, max_length=400)
    body = StreamField(ContentStreamBlock(), blank=True)

    content_panels = Page.content_panels + [
        FieldPanel("intro"),
        InlinePanel("branches", label="Branch"),
        FieldPanel("body"),
    ]

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)
        grouped = {}
        # Orderable's default ordering is sort_order, so editors' drag-and-drop
        # order survives the grouping.
        for branch in self.branches.all():
            grouped.setdefault(branch.region, []).append(branch)
        context["regions"] = sorted(grouped.items())
        return context

    class Meta:
        verbose_name = "Branch index"
