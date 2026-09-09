from django.db import models
from django.utils import timezone
from modelcluster.fields import ParentalKey
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel
from wagtail.fields import RichTextField, StreamField
from wagtail.models import Orderable, Page

from cms.blocks import ContentStreamBlock


class HeroSlide(Orderable):
    page = ParentalKey(
        "cms.HomePage", on_delete=models.CASCADE, related_name="hero_slides"
    )

    image = models.ForeignKey(
        "cms.CustomImage",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    heading = models.CharField(max_length=120)
    text = models.TextField(blank=True, max_length=300)
    cta_label = models.CharField(blank=True, max_length=60)
    cta_page = models.ForeignKey(
        "wagtailcore.Page",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    cta_url = models.URLField(blank=True)

    panels = [
        FieldPanel("image"),
        FieldPanel("heading"),
        FieldPanel("text"),
        MultiFieldPanel(
            [FieldPanel("cta_label"), FieldPanel("cta_page"), FieldPanel("cta_url")],
            heading="Call to action",
        ),
    ]

    @property
    def cta_href(self):
        if self.cta_page:
            return self.cta_page.url
        return self.cta_url

    def __str__(self):
        return self.heading


class HomePage(Page):
    max_count = 1
    parent_page_types = ["wagtailcore.Page"]
    template = "cms/home_page.html"

    LATEST_NEWS_COUNT = 3
    OPEN_JOBS_COUNT = 2

    intro = RichTextField(
        blank=True,
        features=["bold", "italic", "link"],
        help_text="Short lead paragraph shown under the page title.",
    )
    body = StreamField(ContentStreamBlock(), blank=True)

    content_panels = Page.content_panels + [
        InlinePanel("hero_slides", label="Hero slide", max_num=5),
        FieldPanel("intro"),
        FieldPanel("body"),
    ]

    def get_context(self, request, *args, **kwargs):
        # Imported here to avoid a circular import: both modules below name
        # cms.HomePage as their parent page type.
        from cms.models.careers import JobPage
        from cms.models.news import NewsPage

        context = super().get_context(request, *args, **kwargs)
        # descendant_of(self) rather than child_of a named index, so the feeds
        # are simply empty when those index pages do not exist yet.
        context["latest_news"] = list(
            NewsPage.objects.descendant_of(self)
            .live()
            .order_by("-date", "-pk")[: self.LATEST_NEWS_COUNT]
        )
        context["open_jobs"] = list(
            JobPage.objects.descendant_of(self)
            .live()
            .filter(closing_date__gte=timezone.localdate())
            .order_by("closing_date", "title")[: self.OPEN_JOBS_COUNT]
        )
        return context

    class Meta:
        verbose_name = "Home page"
