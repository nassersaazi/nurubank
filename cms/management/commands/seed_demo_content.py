"""Fill an empty database with the demo tree from the spec.

All body copy is lorem ipsum. No real institution, regulator, or person is
named anywhere in this file -- see spec section 3.
"""

import io
from datetime import timedelta

from django.core.files.images import ImageFile
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone
from PIL import Image as PILImage
from wagtail.images import get_image_model
from wagtail.models import Page, Site

from cms.models import (
    Branch,
    BranchIndexPage,
    CareersPage,
    ContactFormField,
    ContactPage,
    HeroSlide,
    HomePage,
    JobPage,
    NewsIndexPage,
    NewsPage,
    ProductIndexPage,
    ProductPage,
    StandardPage,
)
from cms.settings import FooterSettings, NavigationSettings

LOREM = (
    "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod "
    "tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, "
    "quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo."
)
LOREM_SHORT = "Lorem ipsum dolor sit amet, consectetur adipiscing elit."
LOREM_HTML = f"<p>{LOREM}</p><p>{LOREM}</p>"

ACCOUNTS = [
    "Prime Account",
    "Savings Account",
    "Expat Account",
    "Youth Account",
    "Business Account",
    "Group Savings Account",
]
FINANCING = [
    "Asset Financing",
    "SME Financing",
    "Agriculture Financing",
    "School Fees Financing",
    "Home Improvement Financing",
    "Emergency Financing",
]
SERVICES = [
    "School Pay",
    "Mobile Banking",
    "Online Banking",
    "Agency Banking",
    "Prepaid Cards",
]
STANDARD_PAGES = [
    ("About Us", "about"),
    ("Gallery", "gallery"),
    ("Frequently Asked Questions", "faq"),
    ("Tariff Guide", "tariff-guide"),
    ("Privacy Policy", "privacy-policy"),
    ("Terms and Conditions", "terms-and-conditions"),
    ("Pre-Qualification", "pre-qualification"),
]
BRANCHES = [
    ("Ipsum Central", "Central", "Plot 1 Lorem Road"),
    ("Dolor Park", "Central", "Plot 12 Dolor Avenue"),
    ("Amet North", "Northern", "Plot 4 Amet Street"),
    ("Consectetur East", "Eastern", "Plot 9 Consectetur Lane"),
    ("Adipiscing West", "Western", "Plot 22 Adipiscing Close"),
    ("Elit South", "Southern", "Plot 7 Elit Way"),
]
JOBS = [
    ("Branch Operations Officer", "Ipsum City", "full_time"),
    ("Credit Analyst", "Dolor Town", "full_time"),
    ("Agency Banking Supervisor", "Amet Region", "contract"),
    ("Graduate Trainee", "Ipsum City", "internship"),
]
# Placeholder image fills, drawn from the same Deutsche Bank blues as the
# design tokens. These are the most visible colour on the page -- they must
# not drift from the palette.
PALETTE = ["#16184e", "#1e2a78", "#0550d1"]  # the palette, nothing else


class Command(BaseCommand):
    help = "Seed the demo page tree with lorem ipsum content."

    def add_arguments(self, parser):
        parser.add_argument(
            "--fresh",
            action="store_true",
            help="Delete existing pages, images and settings before seeding.",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        root = Page.objects.get(depth=1)
        site = Site.objects.get(is_default_site=True)

        if options["fresh"]:
            site.root_page = root
            site.save()
            Page.objects.filter(depth__gt=1).delete()
            get_image_model().objects.all().delete()
            NavigationSettings.objects.all().delete()
            FooterSettings.objects.all().delete()

        home = self._home(root, site)
        products = self._products(home)
        services = self._services(home)
        news = self._news(home)
        careers = self._careers(home)
        branches = self._branches(home)
        contact = self._contact(home)
        standard = self._standard_pages(home)
        self._hero(home)
        self._settings(products, services, news, careers, branches, contact, standard)

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {Page.objects.live().exclude(depth=1).count()} live pages."
            )
        )

    # --- helpers -------------------------------------------------------

    def _image(self, title, index, size=(1600, 900)):
        buf = io.BytesIO()
        PILImage.new("RGB", size, PALETTE[index % len(PALETTE)]).save(
            buf, format="JPEG", quality=70
        )
        buf.seek(0)
        slug = title.lower().replace(" ", "-")
        return get_image_model().objects.create(
            title=title, file=ImageFile(buf, name=f"{slug}-{index}.jpg")
        )

    def _publish(self, parent, page):
        parent.add_child(instance=page)
        page.save_revision().publish()
        return page

    def _body(self):
        return [
            {"type": "rich_text", "value": LOREM_HTML},
            {
                "type": "card_grid",
                "value": [
                    {"title": f"Lorem {n}", "text": LOREM_SHORT}
                    for n in ("unum", "duo", "tria")
                ],
            },
            {
                "type": "cta",
                "value": {
                    "heading": "Lorem ipsum dolor sit amet",
                    "text": LOREM_SHORT,
                    "link": {"label": "Talk to us", "page": None, "url": "#"},
                },
            },
        ]

    # --- tree ----------------------------------------------------------

    def _home(self, root, site):
        home = HomePage(
            title="Nuru Microfinance Bank",
            slug="home",
            intro=f"<p>{LOREM_SHORT}</p>",
            body=[
                {
                    "type": "stats",
                    "value": [
                        {"value": "24", "label": "Lorem branches"},
                        {"value": "180k", "label": "Ipsum members"},
                        {"value": "12", "label": "Dolor products"},
                        {"value": "98%", "label": "Amet satisfaction"},
                    ],
                },
                {"type": "rich_text", "value": LOREM_HTML},
                {
                    "type": "card_grid",
                    "value": [
                        {"title": t, "text": LOREM_SHORT}
                        for t in (
                            "Integrity",
                            "Ethical practice",
                            "Service excellence",
                            "Innovation",
                            "Community",
                        )
                    ],
                },
            ],
        )
        self._publish(root, home)
        site.root_page = home
        site.save()
        return home

    def _hero(self, home):
        home.hero_slides.add(
            HeroSlide(
                image=self._image("Hero one", 0),
                heading="Lorem ipsum dolor sit amet",
                text=LOREM_SHORT,
                cta_label="Open an account",
                cta_url="#",
            ),
            HeroSlide(
                image=self._image("Hero two", 1),
                heading="Consectetur adipiscing elit",
                text=LOREM_SHORT,
                cta_label="Explore financing",
                cta_url="#",
            ),
            HeroSlide(
                image=self._image("Hero three", 2),
                heading="Sed do eiusmod tempor",
                text=LOREM_SHORT,
                cta_label="Find a branch",
                cta_url="#",
            ),
        )
        home.save()
        home.save_revision().publish()

    def _product_index(self, home, title, slug, entries, category, offset):
        index = self._publish(
            home, ProductIndexPage(title=title, slug=slug, intro=LOREM_SHORT)
        )
        for i, name in enumerate(entries):
            self._publish(
                index,
                ProductPage(
                    title=name,
                    slug=name.lower().replace(" ", "-"),
                    category=category if isinstance(category, str) else category(i),
                    summary=LOREM_SHORT,
                    icon_image=self._image(name, offset + i, size=(256, 256)),
                    key_features=[
                        {"type": "feature", "value": f"Lorem feature {n}"}
                        for n in range(1, 5)
                    ],
                    body=self._body(),
                ),
            )
        return index

    def _products(self, home):
        entries = ACCOUNTS + FINANCING
        return self._product_index(
            home,
            "Products",
            "products",
            entries,
            lambda i: "accounts" if i < len(ACCOUNTS) else "financing",
            offset=10,
        )

    def _services(self, home):
        return self._product_index(
            home, "Services", "services", SERVICES, "services", offset=40
        )

    def _news(self, home):
        index = self._publish(
            home, NewsIndexPage(title="News", slug="news", intro=LOREM_SHORT)
        )
        today = timezone.localdate()
        for i in range(6):
            self._publish(
                index,
                NewsPage(
                    title=f"Lorem ipsum announcement {i + 1}",
                    slug=f"lorem-ipsum-announcement-{i + 1}",
                    date=today - timedelta(days=i * 9),
                    summary=LOREM_SHORT,
                    lead_image=self._image(f"News {i}", 50 + i),
                    body=[{"type": "rich_text", "value": LOREM_HTML}],
                ),
            )
        return index

    def _careers(self, home):
        index = self._publish(
            home,
            CareersPage(
                title="Careers",
                slug="careers",
                intro=LOREM_SHORT,
                body=[{"type": "rich_text", "value": LOREM_HTML}],
            ),
        )
        today = timezone.localdate()
        for i, (title, location, kind) in enumerate(JOBS):
            self._publish(
                index,
                JobPage(
                    title=title,
                    slug=title.lower().replace(" ", "-"),
                    location=location,
                    employment_type=kind,
                    closing_date=today + timedelta(days=14 + i * 7),
                    summary=LOREM_SHORT,
                    body=[{"type": "rich_text", "value": LOREM_HTML}],
                ),
            )
        return index

    def _branches(self, home):
        index = self._publish(
            home, BranchIndexPage(title="Branches", slug="branches", intro=LOREM_SHORT)
        )
        index.branches.add(
            *[
                Branch(
                    name=name,
                    region=region,
                    address=address,
                    phone=f"+256 000 000 {i:03d}",
                    email=f"{name.split()[0].lower()}@example.test",
                    opening_hours="Mon-Fri 08:30-17:00, Sat 09:00-13:00",
                )
                for i, (name, region, address) in enumerate(BRANCHES, start=1)
            ]
        )
        index.save()
        index.save_revision().publish()
        return index

    def _contact(self, home):
        page = self._publish(
            home,
            ContactPage(
                title="Contact Us",
                slug="contact",
                intro=LOREM_SHORT,
                thank_you_text=f"<p>{LOREM_SHORT}</p>",
                from_address="website@example.test",
                to_address="enquiries@example.test",
                subject="Website enquiry",
                body=[{"type": "rich_text", "value": LOREM_HTML}],
            ),
        )
        page.form_fields.add(
            ContactFormField(
                label="Your name", field_type="singleline", required=True, sort_order=0
            ),
            ContactFormField(
                label="Email address", field_type="email", required=True, sort_order=1
            ),
            ContactFormField(
                label="Phone number",
                field_type="singleline",
                required=False,
                sort_order=2,
            ),
            ContactFormField(
                label="Message", field_type="multiline", required=True, sort_order=3
            ),
        )
        page.save()
        page.save_revision().publish()
        return page

    def _standard_pages(self, home):
        created = {}
        for title, slug in STANDARD_PAGES:
            created[slug] = self._publish(
                home,
                StandardPage(
                    title=title,
                    slug=slug,
                    intro=LOREM_SHORT,
                    hero_image=self._image(title, 60 + len(created)),
                    body=self._body()
                    if slug != "faq"
                    else [
                        {
                            "type": "accordion",
                            "value": [
                                {
                                    "question": f"Lorem ipsum question {n}?",
                                    "answer": f"<p>{LOREM_SHORT}</p>",
                                }
                                for n in range(1, 7)
                            ],
                        }
                    ],
                ),
            )
        return created

    # --- settings -------------------------------------------------------

    def _settings(
        self, products, services, news, careers, branches, contact, standard
    ):
        def item(label, page=None, url="", children=()):
            return {
                "type": "item",
                "value": {
                    "label": label,
                    "page": page.pk if page else None,
                    "url": url,
                    "children": [
                        {
                            "label": c_label,
                            "page": c_page.pk if c_page else None,
                            "url": c_url,
                        }
                        for c_label, c_page, c_url in children
                    ],
                },
            }

        NavigationSettings.objects.create(
            primary_nav=[
                item("About Us", standard["about"]),
                item("Products", products),
                item(
                    "Services",
                    services,
                    children=[
                        (s.title, s, "")
                        for s in services.get_children().live().specific()
                    ],
                ),
                item(
                    "More Info",
                    children=[
                        ("News", news, ""),
                        ("Branches", branches, ""),
                        ("Gallery", standard["gallery"], ""),
                        ("FAQ", standard["faq"], ""),
                        ("Careers", careers, ""),
                        ("Tariff Guide", standard["tariff-guide"], ""),
                        ("Pre-Qualification", standard["pre-qualification"], ""),
                    ],
                ),
                item("Contact Us", contact),
            ],
            utility_nav=[
                item("Online Banking", url="#"),
                item("Mobile Banking", url="#"),
                item("Prepaid Cards", url="#"),
            ],
        )

        def link(label, page=None, url=""):
            return {
                "type": "link",
                "value": {
                    "label": label,
                    "page": page.pk if page else None,
                    "url": url,
                },
            }

        product_pages = list(products.get_children().live().specific())
        FooterSettings.objects.create(
            about_text=LOREM,
            address="Plot 1 Lorem Road, Ipsum Business Park",
            phone="+256 000 000 000",
            email="hello@example.test",
            column_one_heading="Accounts",
            column_one_links=[
                link(p.title, p) for p in product_pages if p.category == "accounts"
            ],
            column_two_heading="Financing",
            column_two_links=[
                link(p.title, p) for p in product_pages if p.category == "financing"
            ],
            socials=[
                link("Facebook", url="#"),
                link("X", url="#"),
                link("LinkedIn", url="#"),
            ],
            legal_links=[
                link("FAQs", standard["faq"]),
                link("Privacy Policy", standard["privacy-policy"]),
                link("Terms and Conditions", standard["terms-and-conditions"]),
            ],
        )
