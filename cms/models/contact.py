from django import forms
from django.db import models
from modelcluster.fields import ParentalKey
from wagtail.admin.panels import FieldPanel, FieldRowPanel, InlinePanel, MultiFieldPanel
from wagtail.contrib.forms.forms import FormBuilder
from wagtail.contrib.forms.models import AbstractEmailForm, AbstractFormField
from wagtail.contrib.forms.panels import FormSubmissionsPanel
from wagtail.fields import RichTextField, StreamField

from cms.blocks import ContentStreamBlock


def _reject_if_honeypot_filled(self):
    if self.cleaned_data.get("website"):
        raise forms.ValidationError("This submission was rejected.")
    return ""


class HoneypotFormBuilder(FormBuilder):
    """Appends a decoy field. Automated submitters fill it; humans never see it.

    FormBuilder.get_form_class() builds the form class from the `formfields`
    mapping, so a `clean_<name>` callable placed there becomes a real form
    method. That is the whole trick -- no extra dependency.
    """

    @property
    def formfields(self):
        fields = super().formfields
        fields["website"] = forms.CharField(
            required=False,
            label="Website",
            widget=forms.TextInput(attrs={"autocomplete": "off", "tabindex": "-1"}),
        )
        fields["clean_website"] = _reject_if_honeypot_filled
        return fields


class ContactFormField(AbstractFormField):
    page = ParentalKey(
        "cms.ContactPage", on_delete=models.CASCADE, related_name="form_fields"
    )


class ContactPage(AbstractEmailForm):
    """Public enquiry form.

    Do NOT add fields that collect credentials or identity documents -- no PIN,
    password, account number, or national ID. This form is unauthenticated and
    its submissions are stored in plain text in the Wagtail admin.
    """

    template = "cms/contact_page.html"
    landing_page_template = "cms/contact_page_landing.html"
    parent_page_types = ["cms.HomePage"]
    subpage_types = []
    max_count = 1

    form_builder = HoneypotFormBuilder

    intro = models.TextField(blank=True, max_length=400)
    body = StreamField(ContentStreamBlock(), blank=True)
    thank_you_text = RichTextField(blank=True, features=["bold", "italic", "link"])

    content_panels = AbstractEmailForm.content_panels + [
        FormSubmissionsPanel(),
        FieldPanel("intro"),
        InlinePanel("form_fields", label="Form fields"),
        FieldPanel("thank_you_text"),
        FieldPanel("body"),
        MultiFieldPanel(
            [
                FieldRowPanel([FieldPanel("from_address"), FieldPanel("to_address")]),
                FieldPanel("subject"),
            ],
            heading="Email notification",
        ),
    ]

    def get_form(self, *args, **kwargs):
        form = super().get_form(*args, **kwargs)
        for name, field in form.fields.items():
            if name == "website":
                continue
            css = (
                "w-full rounded-md border border-brand-100 px-3 py-2 "
                "focus-visible:outline-none focus-visible:ring-2 "
                "focus-visible:ring-brand-700"
            )
            described_by = []
            if field.help_text:
                described_by.append(f"id_{name}_help")
            if form.is_bound and form.errors.get(name):
                described_by.append(f"id_{name}_error")
                field.widget.attrs["aria-invalid"] = "true"
                css += " border-red-400"
            if described_by:
                field.widget.attrs["aria-describedby"] = " ".join(described_by)
            field.widget.attrs["class"] = css
        return form

    class Meta:
        verbose_name = "Contact page"
