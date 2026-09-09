from cms.models.branches import Branch, BranchIndexPage
from cms.models.careers import CareersPage, JobPage
from cms.models.contact import ContactFormField, ContactPage
from cms.models.home import HeroSlide, HomePage
from cms.models.media import CustomDocument, CustomImage, Rendition
from cms.models.news import NewsIndexPage, NewsPage
from cms.models.products import ProductIndexPage, ProductPage
from cms.models.standard import StandardPage

# Wagtail settings models live in cms/settings.py, which Django's model
# autodiscovery does not walk. Importing it here registers them with the app.
from cms import settings as _settings  # noqa: E402,F401  isort:skip

__all__ = [
    "Branch",
    "BranchIndexPage",
    "CareersPage",
    "ContactFormField",
    "ContactPage",
    "CustomDocument",
    "CustomImage",
    "HeroSlide",
    "HomePage",
    "JobPage",
    "NewsIndexPage",
    "NewsPage",
    "ProductIndexPage",
    "ProductPage",
    "Rendition",
    "StandardPage",
]
