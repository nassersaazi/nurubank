from django.core import mail
from wagtail.test.utils import WagtailPageTestCase

from cms.models import ContactFormField, ContactPage
from cms.tests.helpers import make_home


class ContactPageTests(WagtailPageTestCase):
    def setUp(self):
        self.home = make_home()
        self.page = ContactPage(
            title="Contact Us",
            slug="contact",
            intro="Lorem ipsum contact.",
            thank_you_text="<p>Gratias tibi ago.</p>",
            to_address="enquiries@example.test",
            from_address="website@example.test",
            subject="Website enquiry",
        )
        self.home.add_child(instance=self.page)
        self.page.form_fields.add(
            ContactFormField(label="Your name", field_type="singleline", required=True),
            ContactFormField(label="Email address", field_type="email", required=True),
            ContactFormField(label="Message", field_type="multiline", required=True),
        )
        self.page.save()
        self.page.save_revision().publish()

    def test_form_renders_a_label_for_every_field(self):
        response = self.client.get(self.page.url)
        self.assertEqual(response.status_code, 200)
        for label in ["Your name", "Email address", "Message"]:
            self.assertContains(response, label)

    def test_honeypot_field_is_present_and_hidden_from_assistive_tech(self):
        response = self.client.get(self.page.url)
        self.assertContains(response, 'name="website"')
        self.assertContains(response, 'aria-hidden="true"')

    def test_valid_submission_is_stored_and_emailed(self):
        response = self.client.post(
            self.page.url,
            {
                "your_name": "Lorem Ipsum",
                "email_address": "lorem@example.test",
                "message": "Dolor sit amet.",
                "website": "",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Gratias tibi ago.")
        self.assertEqual(self.page.get_submission_class().objects.count(), 1)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, ["enquiries@example.test"])

    def test_submission_with_the_honeypot_filled_is_rejected(self):
        response = self.client.post(
            self.page.url,
            {
                "your_name": "Bot",
                "email_address": "bot@example.test",
                "message": "spam",
                "website": "https://spam.example.test",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.page.get_submission_class().objects.count(), 0)
        self.assertEqual(len(mail.outbox), 0)

    def test_invalid_submission_reports_errors_accessibly(self):
        response = self.client.post(self.page.url, {"your_name": "", "website": ""})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "aria-describedby=")
        self.assertContains(response, 'aria-invalid="true"')
        self.assertEqual(self.page.get_submission_class().objects.count(), 0)
