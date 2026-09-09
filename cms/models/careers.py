from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.db import models
from django.utils import timezone
from wagtail.admin.panels import FieldPanel
from wagtail.fields import StreamField
from wagtail.models import Page
from wagtail.search import index

from cms.blocks import ContentStreamBlock


class JobPage(Page):
    EMPLOYMENT_TYPES = [
        ("full_time", "Full time"),
        ("part_time", "Part time"),
        ("contract", "Contract"),
        ("internship", "Internship"),
    ]

    template = "cms/job_page.html"
    parent_page_types = ["cms.CareersPage"]
    subpage_types = []

    location = models.CharField(max_length=120)
    employment_type = models.CharField(
        max_length=20, choices=EMPLOYMENT_TYPES, default="full_time"
    )
    closing_date = models.DateField(help_text="Last day applications are accepted.")
    summary = models.TextField(max_length=400)
    body = StreamField(ContentStreamBlock(), blank=True)

    content_panels = Page.content_panels + [
        FieldPanel("location"),
        FieldPanel("employment_type"),
        FieldPanel("closing_date"),
        FieldPanel("summary"),
        FieldPanel("body"),
    ]

    search_fields = Page.search_fields + [
        index.SearchField("summary"),
        index.SearchField("body"),
        index.FilterField("closing_date"),
    ]

    @property
    def is_open(self):
        """Open through the end of the closing date itself."""
        return self.closing_date >= timezone.localdate()

    class Meta:
        verbose_name = "Job posting"


class CareersPage(Page):
    template = "cms/careers_page.html"
    parent_page_types = ["cms.HomePage"]
    subpage_types = ["cms.JobPage"]

    PER_PAGE = 10

    intro = models.TextField(blank=True, max_length=400)
    body = StreamField(ContentStreamBlock(), blank=True)

    content_panels = Page.content_panels + [FieldPanel("intro"), FieldPanel("body")]

    def open_jobs(self):
        return (
            JobPage.objects.child_of(self)
            .live()
            .filter(closing_date__gte=timezone.localdate())
            .order_by("closing_date", "title")
        )

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)
        paginator = Paginator(self.open_jobs(), self.PER_PAGE)
        try:
            page_obj = paginator.page(request.GET.get("page"))
        except PageNotAnInteger:
            page_obj = paginator.page(1)
        except EmptyPage:
            page_obj = paginator.page(paginator.num_pages)
        context["jobs"] = page_obj
        context["page_obj"] = page_obj
        return context

    class Meta:
        verbose_name = "Careers page"
