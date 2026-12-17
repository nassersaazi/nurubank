"""Populate nurubank with AIFSDI's real website material.

Run with:
    .venv/bin/python manage.py shell --settings=nurubank.settings.dev < populate_aifsdi.py
"""
from wagtail.models import Page, Site

from cms.models.home import HomePage, HeroSlide
from cms.models.products import ProductPage

TAGLINE = "Empowering Communities Through Ethical Finance"
SITE_NAME = "AIFSDI"

VISION = (
    "To become Uganda's leading provider of ethical, Sharia-compliant "
    "microfinance services that empower marginalized communities, foster "
    "entrepreneurship, and promote socio-economic development."
)
MISSION = (
    "To deliver accessible, affordable, and Islamic-compliant financial "
    "products to micro-entrepreneurs and underserved populations, fostering "
    "financial inclusion and social equity."
)


def rt(html):
    return [("rich_text", html)]


def h(text):
    return f"<h2>{text}</h2>"


def p(text):
    return f"<p>{text}</p>"


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


# --------------------------------------------------------------------------
# 1. Site name
# --------------------------------------------------------------------------
site = Site.objects.first()
site.site_name = SITE_NAME
site.save()
print(f"Site name -> {site.site_name}")

# --------------------------------------------------------------------------
# 2. Home page
# --------------------------------------------------------------------------
home = HomePage.objects.first()


def page(slug):
    return Page.objects.filter(slug=slug, live=True).first()


def card(title, text, label=None, slug=None):
    c = {"title": title, "text": text}
    if label:
        c["link"] = {"label": label, "page": page(slug)}
    return c


# The page's H1 is the organisation name (kept for screen readers and SEO);
# the hero carries the visible message, as on a bank's landing page.
home.intro = ""

home.hero_slides.all().delete()
for heading, text, cta_label, cta_slug in [
    (
        "Interest-free finance to grow your business",
        "Shariah-compliant financing, savings and business support for "
        "micro-entrepreneurs, traders and farmers across Uganda.",
        "Explore financing",
        "products",
    ),
    (
        "Finance that respects your faith",
        "No riba, no hidden charges. Every product is built on an Islamic "
        "contract you can understand.",
        "Check if you qualify",
        "pre-qualification",
    ),
]:
    HeroSlide.objects.create(
        page=home,
        heading=heading,
        text=text,
        cta_label=cta_label,
        cta_page=page(cta_slug),
    )

home.body = [
    (
        "section",
        {
            "heading": "How can we help you today?",
            "cards": [
                card("Get financing", "Capital for stock, equipment, farming or emergencies, with no interest.", "See financing", "products"),
                card("Save with us", "Islamic savings accounts: no interest earned or paid, no compromise.", "Open an account", "islamic-savings"),
                card("Check if you qualify", "Answer a few questions to see which product fits you.", "Start now", "pre-qualification"),
                card("Find a branch", "Visit us in person and speak to a loan officer.", "Find a branch", "branches"),
            ],
        },
    ),
    (
        "section",
        {
            "heading": "Financing built on Islamic contracts",
            "intro": "Each product follows a contract recognised in Islamic finance, so you always know how the cost is set.",
            "link": {"label": "See all products", "page": page("products")},
            "tinted": True,
            "cards": [
                card("Murabaha", "We buy the goods you need and sell them to you at a fixed, agreed mark-up.", "Learn more", "murabaha"),
                card("Musharakah", "We invest alongside you and share profit and risk in an agreed ratio.", "Learn more", "musharakah"),
                card("Qard Hasan", "A benevolent, interest-free loan: you repay only what you borrowed.", "Learn more", "qard-hasan"),
            ],
        },
    ),
    (
        "section",
        {
            "heading": "How to get financing",
            "intro": "Three steps from first question to funds in hand.",
            "numbered": True,
            "cards": [
                card("Check if you qualify", "Tell us about you and your business. It takes a few minutes."),
                card("Meet a loan officer", "Visit a branch to agree the product, the amount and the repayment plan."),
                card("Receive funds and support", "Get your financing, plus business guidance and financial literacy training."),
            ],
        },
    ),
    (
        "stats",
        [
            {"value": "0%", "label": "Interest (riba) on every product"},
            {"value": "5", "label": "Islamic financing products"},
            {"value": "4", "label": "Business support services"},
            {"value": "100%", "label": "Shariah-compliant"},
        ],
    ),
    (
        "section",
        {
            "heading": "Why AIFSDI",
            "link": {"label": "About us", "page": page("about")},
            "cards": [
                card("Faith-aligned", "Every product and process is guided by Islamic ethical principles."),
                card("Fair and transparent", "Fixed, agreed costs. No interest, no hidden charges, no surprises."),
                card("More than money", "Business advisory, mentorship and financial literacy come with your financing."),
            ],
        },
    ),
    (
        "cta",
        {
            "heading": "Ready to grow your business?",
            "text": "Check which product fits you, or talk to our team.",
            "link": {"label": "Check if you qualify", "page": page("pre-qualification")},
        },
    ),
]
home.specific.save_revision().publish()
print("Home page populated")

# --------------------------------------------------------------------------
# 3. About Us
# --------------------------------------------------------------------------
about = Page.objects.filter(slug="about").first()
if about:
    about = about.specific
    about.title = "About Us"
    about.intro = (
        "AIFSDI is a Uganda-registered organization dedicated to expanding "
        "financial inclusion through Shariah-compliant solutions."
    )
    about.body = [
        (
            "rich_text",
            h("Who we are")
            + p(
                "The Africa Islamic Finance and Social Development Initiative "
                "(AIFSDI) is a Uganda-registered organization dedicated to "
                "expanding financial inclusion through Shariah-compliant "
                "solutions. We exist to ensure that micro-entrepreneurs and "
                "underserved populations — those too often excluded from "
                "conventional finance — can access the capital and services they "
                "need to build dignified, self-reliant livelihoods."
            )
            + h("Our mission")
            + p(MISSION)
            + h("Our vision")
            + p(
                "A Uganda — and a wider Africa — where every person, regardless "
                "of income or background, can participate fully in the economy "
                "through financial services that respect their faith, values, and "
                "dignity."
            ),
        ),
        (
            "rich_text",
            h("What we do")
            + p(
                "AIFSDI bridges the gap between Islamic finance principles and "
                "grassroots economic empowerment. Our work centers on:"
            )
            + ul(
                [
                    "<strong>Shariah-Compliant Microfinance</strong> — Interest-free "
                    "(Riba-free) financing structured around Islamic contracts such "
                    "as Murabaha, Musharakah, and Qard Hasan, designed for the "
                    "realities of small-scale enterprise.",
                    "<strong>Micro-Entrepreneur Support</strong> — Tailored "
                    "financial products and accompanying business guidance for "
                    "traders, artisans, farmers, and small business owners.",
                    "<strong>Financial Inclusion for the Underserved</strong> — "
                    "Reaching women, youth, rural communities, and others who face "
                    "barriers to formal financial services.",
                    "<strong>Social Development</strong> — Programs that link "
                    "financial access to broader outcomes in education, health, "
                    "and community wellbeing.",
                    "<strong>Islamic Finance Awareness</strong> — Education and "
                    "outreach that helps communities understand and benefit from "
                    "ethical, faith-aligned finance.",
                ]
            ),
        ),
        (
            "rich_text",
            h("Our values")
            + p("Five principles shape every product we offer and every decision we make."),
        ),
        (
            "card_grid",
            [
                {"title": title, "text": text}
                for title, text in [
                    ("Shariah Compliance", "Every product and process is guided by Islamic ethical principles."),
                    ("Inclusion", "Serving marginalized groups regardless of gender, ethnicity, or religion."),
                    ("Affordability", "Fair, accessible pricing that does not burden the people we serve."),
                    ("Social Equity", "We measure success by the wellbeing of communities, not just returns."),
                    ("Integrity & Transparency", "We operate with honesty, accountability, and respect for those we serve."),
                ]
            ],
        ),
        (
            "rich_text",
            h("Who we serve")
            + ul(
                [
                    "Micro-entrepreneurs and small business owners",
                    "Women and youth seeking economic independence",
                    "Rural and low-income households",
                    "Communities with limited access to conventional banking",
                ]
            )
            + h("Why Islamic finance")
            + p(
                "Islamic finance is built on risk-sharing, asset-backing, and the "
                "prohibition of interest and exploitation — principles that align "
                "naturally with the needs of low-income communities. By offering "
                "products rooted in these values, AIFSDI provides an alternative "
                "that is both ethically sound and practically effective."
            )
            + h("Our commitment")
            + p(
                "We are committed to fostering financial inclusion and social "
                "equity across Uganda by proving that finance can be a force for "
                "good — ethical, accessible, and transformative for the people who "
                "need it most."
            ),
        ),
        (
            "cta",
            {
                "heading": "Get involved",
                "text": "Whether you are a micro-entrepreneur seeking support, a "
                        "partner organization, a funder, or a community leader, we "
                        "welcome the opportunity to work together.",
                "link": {"label": "Contact us", "page": Page.objects.filter(slug="contact", live=True).first()},
            },
        ),
    ]
    about.specific.save_revision().publish()
    print("About Us populated")
else:
    print("!! About Us page not found")

# --------------------------------------------------------------------------
# 4. Products index intro
# --------------------------------------------------------------------------
pindex = Page.objects.filter(slug="products").first()
if pindex:
    pindex = pindex.specific
    pindex.intro = (
        "Interest-free, Shariah-compliant financing designed for the realities "
        "of small-scale enterprise across Uganda."
    )
    pindex.specific.save_revision().publish()
    print("Products index populated")

# --------------------------------------------------------------------------
# 5. Product pages — align summaries with "What We Do"
# --------------------------------------------------------------------------
product_copy = {
    "asset-financing": (
        "Shariah-compliant financing to acquire the equipment, tools and assets "
        "your business needs — structured so you pay no interest.",
        ["Riba-free, asset-backed structure", "Fixed, transparent cost", "Terms matched to your cash flow"],
    ),
    "sme-financing": (
        "Working capital and growth financing for small and medium enterprises, "
        "structured on Islamic contracts.",
        ["Finance for stock, equipment and expansion", "Business guidance alongside the money", "Designed for traders and artisans"],
    ),
    "agriculture-financing": (
        "Seasonal and asset financing for farmers and agri-enterprises, timed to "
        "the realities of the harvest.",
        ["Inputs, equipment and livestock", "Repayment aligned to harvest cycles", "Serving rural smallholders"],
    ),
    "school-fees-financing": (
        "Affordable, interest-free support to keep children in school — because "
        "education should never wait on cash flow.",
        ["Spread school fees across the term", "No interest, no hidden charges", "For parents and guardians"],
    ),
    "home-improvement-financing": (
        "Financing to make your home safer, healthier and more dignified, on "
        "Shariah-compliant terms.",
        ["Repairs, extension and sanitation", "Asset-backed, interest-free", "Fixed and predictable"],
    ),
    "emergency-financing": (
        "Fast, interest-free support when the unexpected happens — structured as "
        "benevolent financing where possible.",
        ["For urgent, unforeseen needs", "Qard Hasan where applicable", "Dignified, non-exploitative terms"],
    ),
}

for page in ProductPage.objects.all():
    copy = product_copy.get(page.slug)
    if not copy:
        continue
    summary, features = copy
    page.summary = summary
    page.key_features = [("feature", f) for f in features]
    page.specific.save_revision().publish()
    print(f"Product populated: {page.title}")

print("DONE")
