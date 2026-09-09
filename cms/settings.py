from django.db import models
from wagtail.admin.panels import FieldPanel, MultiFieldPanel
from wagtail.contrib.settings.models import BaseGenericSetting, register_setting
from wagtail.fields import StreamField

from cms.blocks import LinkBlock, MenuItemBlock


@register_setting(icon="list-ul")
class NavigationSettings(BaseGenericSetting):
    primary_nav = StreamField(
        [("item", MenuItemBlock())],
        blank=True,
        help_text="Main navigation. Items may have one level of dropdown children.",
    )
    utility_nav = StreamField(
        [("item", MenuItemBlock())],
        blank=True,
        help_text="Small links in the top bar. Dropdown children are ignored here.",
    )

    panels = [FieldPanel("primary_nav"), FieldPanel("utility_nav")]

    class Meta:
        verbose_name = "Navigation"


@register_setting(icon="site")
class FooterSettings(BaseGenericSetting):
    about_text = models.TextField(blank=True, max_length=600)
    address = models.CharField(blank=True, max_length=255)
    phone = models.CharField(blank=True, max_length=64)
    email = models.EmailField(blank=True)

    column_one_heading = models.CharField(blank=True, max_length=60, default="Accounts")
    column_one_links = StreamField([("link", LinkBlock())], blank=True)
    column_two_heading = models.CharField(blank=True, max_length=60, default="Financing")
    column_two_links = StreamField([("link", LinkBlock())], blank=True)

    socials = StreamField([("link", LinkBlock())], blank=True)
    legal_links = StreamField([("link", LinkBlock())], blank=True)

    panels = [
        FieldPanel("about_text"),
        MultiFieldPanel(
            [FieldPanel("address"), FieldPanel("phone"), FieldPanel("email")],
            heading="Head office",
        ),
        MultiFieldPanel(
            [FieldPanel("column_one_heading"), FieldPanel("column_one_links")],
            heading="Footer column one",
        ),
        MultiFieldPanel(
            [FieldPanel("column_two_heading"), FieldPanel("column_two_links")],
            heading="Footer column two",
        ),
        FieldPanel("socials"),
        FieldPanel("legal_links"),
    ]

    class Meta:
        verbose_name = "Footer"
