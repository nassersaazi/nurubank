"""Replace the product catalogue with AIFSDI's real portfolio (section 5).

Core products: Qard Hasan, Murabaha, Musharakah, Mudarabah, Zakat & Sadaqah
Ancillary services: Savings, Financial literacy, Business advisory, Mobile banking

Run with:
    .venv/bin/python manage.py shell --settings=nurubank.settings.dev < populate_products.py
"""
from wagtail.models import Page

from cms.models.products import ProductPage

index = Page.objects.filter(slug="products").first().specific

CORE = [
    dict(
        slug="qard-hasan",
        title="Qard Hasan (Interest-Free Loan)",
        summary=(
            "A benevolent, interest-free loan for emergencies, working capital "
            "or essential social needs — you repay only the principal."
        ),
        features=[
            "No interest and no profit charged",
            "For emergencies, working capital and social needs",
            "Repay only the amount you borrowed",
        ],
        body="""
            <p>Qard Hasan is the benevolent loan at the heart of Islamic finance.
            AIFSDI lends a sum of money with no interest and no profit added, and
            the borrower repays only the principal amount.</p>
            <p>We use it for emergencies, short-term working capital, and essential
            social needs, so that a sudden expense never has to become a choice
            between dignity and survival.</p>
            <h3>Who it is for</h3>
            <p>Households facing an unexpected cost, and micro-entrepreneurs who
            need a small, short-term bridge to keep trading.</p>
        """,
    ),
    dict(
        slug="murabaha",
        title="Murabaha (Cost-Plus Financing)",
        summary=(
            "We buy the equipment, raw materials or inventory you need and sell "
            "it to you at a fixed, transparent mark-up — no interest involved."
        ),
        features=[
            "Fixed, agreed price known upfront",
            "For equipment, raw materials and inventory",
            "Asset-backed, so the risk is shared",
        ],
        body="""
            <p>Murabaha is cost-plus financing. Rather than lending money and
            charging interest, AIFSDI purchases the asset you need and resells it
            to you at a pre-agreed mark-up, payable in instalments.</p>
            <p>Because the financing is tied to a real, tangible asset, the
            arrangement is permissible under Shariah — and you know the total
            price from the start, with no hidden or compounding charges.</p>
            <h3>Who it is for</h3>
            <p>Businesses purchasing equipment or machinery, and traders stocking
            raw materials or inventory.</p>
        """,
    ),
    dict(
        slug="musharakah",
        title="Musharakah (Partnership Financing)",
        summary=(
            "Joint-venture financing where we share both the capital and the risk, "
            "and divide profit according to an agreed ratio."
        ),
        features=[
            "Shared capital, shared risk",
            "Profits split by an agreed ratio",
            "Built for genuine business partnerships",
        ],
        body="""
            <p>Musharakah is partnership financing. AIFSDI and the entrepreneur
            contribute capital to a venture together and share the profit in a
            ratio agreed in advance.</p>
            <p>Because risk is shared rather than shifted onto the borrower alone,
            the relationship is a genuine partnership — which is precisely what
            Islamic finance intends.</p>
            <h3>Who it is for</h3>
            <p>Entrepreneurs and established businesses seeking a capital partner
            for a specific venture or expansion.</p>
        """,
    ),
    dict(
        slug="mudarabah",
        title="Mudarabah (Profit-Sharing)",
        summary=(
            "We provide the capital, you provide the enterprise and expertise, "
            "and profits are shared on a pre-agreed basis."
        ),
        features=[
            "Capital from AIFSDI, effort from you",
            "Profit-sharing on a pre-agreed basis",
            "For entrepreneurial ventures",
        ],
        body="""
            <p>Mudarabah is profit-sharing investment. AIFSDI supplies the capital
            and the entrepreneur supplies the work, management and expertise.</p>
            <p>Any profit is divided according to a ratio agreed in advance. If
            the venture makes no profit, the financier bears the financial loss —
            a structure that aligns incentives far better than a fixed interest
            charge ever could.</p>
            <h3>Who it is for</h3>
            <p>Entrepreneurs with a sound idea and the skills to deliver it, but
            who lack the starting capital.</p>
        """,
    ),
    dict(
        slug="zakat-and-sadaqah",
        title="Zakat and Sadaqah Services",
        summary=(
            "Channels for Zakat and Sadaqah that direct charitable giving into "
            "social welfare and community development."
        ),
        features=[
            "Shariah-compliant collection and distribution",
            "Directed to social welfare",
            "Supporting community development",
        ],
        body="""
            <p>Zakat and Sadaqah are among the most important instruments of social
            justice in Islam. AIFSDI provides secure, Shariah-compliant channels
            for collecting and distributing them.</p>
            <p>Funds are directed into social welfare and community development —
            reaching the people the obligation to give was always meant to reach.</p>
            <h3>Who it is for</h3>
            <p>Donors seeking a trustworthy channel for their Zakat and Sadaqah,
            and community members entitled to receive them.</p>
        """,
    ),
]

ANCILLARY = [
    dict(
        slug="islamic-savings",
        title="Islamic Savings Accounts",
        summary=(
            "Savings accounts structured on Islamic principles — no interest "
            "earned or paid, and no compromise on your faith."
        ),
        features=[
            "Shariah-compliant structure",
            "No interest (riba) earned or paid",
            "Safe, accessible place to grow savings",
        ],
        body="""
            <p>A place to keep and grow your savings without contravening Islamic
            principles. Our savings products are structured so that no interest is
            earned or paid.</p>
            <p>Savings support both household resilience and access to future
            financing — they are the foundation of financial security.</p>
        """,
    ),
    dict(
        slug="financial-literacy",
        title="Financial Literacy Programmes",
        summary=(
            "Training that helps individuals and businesses understand money, "
            "budgeting, savings and responsible credit."
        ),
        features=[
            "Practical budgeting and saving skills",
            "Understanding credit and risk",
            "Delivered for individuals and groups",
        ],
        body="""
            <p>Financial access only delivers its full benefit when people
            understand how to use it. Our financial literacy programmes teach
            budgeting, saving, debt management and the principles of Islamic
            finance.</p>
            <p>Knowledge is the difference between a loan that builds a business
            and one that becomes a burden.</p>
        """,
    ),
    dict(
        slug="business-advisory",
        title="Business Advisory and Mentorship",
        summary=(
            "Practical guidance and mentorship for micro-entrepreneurs — from "
            "business planning to growth."
        ),
        features=[
            "Business planning support",
            "Ongoing mentorship",
            "Advice for growth and resilience",
        ],
        body="""
            <p>Financing is only part of the answer. Our advisory and mentorship
            services help entrepreneurs plan, manage and grow their enterprises —
            covering records, pricing, cash flow and expansion.</p>
            <p>Mentorship pairs clients with people who have walked the same road,
            so that experience is shared rather than rediscovered at cost.</p>
        """,
    ),
    dict(
        slug="mobile-banking",
        title="Mobile Banking Solutions",
        summary=(
            "Mobile access to our services that increases reach and convenience, "
            "wherever you are."
        ),
        features=[
            "Access services from your phone",
            "Wider reach, including rural communities",
            "Convenient repayments and savings",
        ],
        body="""
            <p>Mobile banking extends our services beyond our branches, reaching
            clients in rural and remote areas where a physical visit is difficult
            or costly.</p>
            <p>Clients can access services, manage savings and make repayments
            conveniently from a mobile phone.</p>
        """,
    ),
]


def make_product(spec):
    existing = ProductPage.objects.filter(slug=spec["slug"]).first()
    if existing:
        page = existing
    else:
        page = ProductPage(slug=spec["slug"])
    page.title = spec["title"]
    page.summary = spec["summary"]
    page.key_features = [("feature", f) for f in spec["features"]]
    page.body = [("rich_text", spec["body"])]
    if not existing:
        index.add_child(instance=page)
    page.save_revision().publish()
    print(f"  {'updated' if existing else 'created'}: {page.title}")


print("=== Core products ===")
for spec in CORE:
    make_product(spec)

print("=== Ancillary services ===")
for spec in ANCILLARY:
    make_product(spec)

# Retire the old generic product pages
OLD = [
    "asset-financing",
    "sme-financing",
    "agriculture-financing",
    "school-fees-financing",
    "home-improvement-financing",
    "emergency-financing",
]
print("=== Retiring old generic pages ===")
for slug in OLD:
    page = ProductPage.objects.filter(slug=slug).first()
    if page:
        page.unpublish()
        print(f"  unpublished: {page.title}")

# Point the footer at the new catalogue instead of the retired pages.
from cms.settings import FooterSettings  # noqa: E402


def links(slugs):
    out = []
    for slug in slugs:
        page = Page.objects.filter(slug=slug, live=True).first()
        if page:
            label = page.title.split(" (")[0]  # "Murabaha (Cost-Plus...)" -> "Murabaha"
            out.append(("link", {"label": label, "page": page, "url": ""}))
    return out


footer = FooterSettings.objects.first() or FooterSettings()
footer.column_one_heading = "Financing"
footer.column_one_links = links([s["slug"] for s in CORE])
footer.column_two_heading = "Services"
footer.column_two_links = links([s["slug"] for s in ANCILLARY])
footer.save()
print("=== Footer links updated ===")

print("DONE")
