from django.test import TestCase
from wagtail.documents import get_document_model
from wagtail.images import get_image_model


class CustomMediaModelTests(TestCase):
    def test_image_model_is_project_owned(self):
        self.assertEqual(get_image_model()._meta.label, "cms.CustomImage")

    def test_document_model_is_project_owned(self):
        self.assertEqual(get_document_model()._meta.label, "cms.CustomDocument")

    def test_rendition_model_points_at_custom_image(self):
        rendition_model = get_image_model().renditions.rel.related_model
        rendition_field = rendition_model._meta.get_field("image")
        self.assertEqual(rendition_field.related_model._meta.label, "cms.CustomImage")
