# Nuru Microfinance Bank — Website Design & Architecture Spec

**Date:** 2026-09-09
**Status:** Approved for planning
**Reference site:** https://salaambank.co.ug/ (structure only — no copy, assets, or branding is reused)

---

## 1. Goal

A brochure + content-managed marketing website for **Nuru Microfinance Bank**, a
**fictional** East African microfinance institution. Wagtail is the CMS. All
launch copy is lorem ipsum; the deliverable is the content model, navigation,
design system, and templates — not the words.

## 2. Non-goals

Explicitly out of scope. Each is a separate project if it ever happens.

- Transactional banking (accounts, balances, transfers, KYC, auth for customers).
- Loan application processing. The site collects an *enquiry*, nothing more.
- Payment integration, mobile-money integration, USSD.
- Multilingual content (`wagtail-localize`). Content model stays i18n-agnostic;
  no `TranslatableMixin` added speculatively.
- Site search. The reference site has none and the tree is ~40 pages.
- A customer portal, dashboards, or logged-in areas beyond the Wagtail admin.

## 3. Placeholder-content notice

Nuru Microfinance Bank does not exist. A site that presents itself as a licensed
deposit-taking institution is materially misleading even as a demo. Therefore:

- Seed content **must not** name or link real regulators (Bank of Uganda, Deposit
  Protection Fund, URA, FIA) or real partner institutions. Placeholder regulator
  names are fictional and obviously so.
- The base template renders a persistent, non-dismissible demo banner
  (`partials/demo_banner.html`) reading: *"Demonstration site. Nuru Microfinance
  Bank is a fictional institution. Nothing here is a financial offer."*
- Removing that banner is a deliberate act requiring a real licence. It is not a
  template detail; it is a project constraint.

## 4. Information architecture

Mapped from the reference site, collapsed onto the smallest set of page types
that serves it.

### 4.1 Page tree

```
/ (HomePage)
├── about/                    StandardPage
├── products/                 ProductIndexPage    (category: accounts, financing)
│   ├── prime-account/        ProductPage
│   ├── savings-account/      ProductPage
│   ├── expat-account/        ProductPage
│   ├── youth-account/        ProductPage
│   ├── business-account/     ProductPage
│   ├── group-savings/        ProductPage
│   ├── asset-financing/      ProductPage
│   ├── sme-financing/        ProductPage
│   ├── agriculture-financing/ProductPage
│   ├── school-fees-financing/ProductPage
│   ├── home-improvement/     ProductPage
│   └── emergency-financing/  ProductPage
├── services/                 ProductIndexPage    (category: services)
│   ├── school-pay/           ProductPage
│   ├── mobile-banking/       ProductPage
│   ├── online-banking/       ProductPage
│   ├── agency-banking/       ProductPage
│   └── prepaid-cards/        ProductPage
├── news/                     NewsIndexPage
│   └── <slug>/               NewsPage
├── careers/                  CareersPage
│   └── <slug>/               JobPage
├── branches/                 BranchIndexPage     (branches are inline orderables)
├── gallery/                  StandardPage        (GalleryBlock)
├── faq/                      StandardPage        (AccordionBlock)
├── tariff-guide/             StandardPage        (TableBlock + DocumentListBlock)
├── privacy-policy/           StandardPage
├── terms-and-conditions/     StandardPage
└── contact/                  ContactPage         (Wagtail form page)
```

### 4.2 Why so few page models

The reference site has ~14 nav destinations. Ten of them are "a heading and some
formatted content" — About, FAQ, Gallery, Tariff Guide, Pre-Qualification,
Privacy, Terms. Those are **one** model (`StandardPage`) plus StreamField blocks.
Accounts, financing products, and the five "Services" differ only in *category*
and where they list — one model (`ProductPage`) with a `category` field, not
separate models.

Ten page models total:

| Model | Parent | Covers |
|---|---|---|
| `HomePage` | site root | Home |
| `StandardPage` | any | About, FAQ, Gallery, Tariff Guide, Privacy, Terms, Pre-Qualification |
| `ProductIndexPage` | HomePage | Products |
| `ProductPage` | ProductIndexPage | 6 financing products |
| `NewsIndexPage` | HomePage | News |
| `NewsPage` | NewsIndexPage | Articles |
| `CareersPage` | HomePage | Careers |
| `JobPage` | CareersPage | Job postings |
| `BranchIndexPage` | HomePage | Branches |
| `ContactPage` | HomePage | Contact Us |

## 5. Navigation

The reference site groups nav items in ways the URL tree does not mirror ("More
Info" holds News, Branches, Gallery, FAQ, Careers, downloads). Deriving nav from
`show_in_menus` + page depth would force those pages to become children of a
grouping page and mangle their URLs.

**Decision:** navigation is editor-controlled data in a Wagtail generic setting,
not derived from the tree and not a third-party menu package.

- `NavigationSettings.primary_nav` — StreamField of `MenuItemBlock`
  (label + page-or-URL + optional list of child `MenuItemBlock`s). Two levels max.

`wagtailmenus` is rejected: a third-party package with uncertain Wagtail 8
support, for ~30 lines of blocks.

## 6. Design system

### 6.1 Brand

Africa Islamic Finance and Social Development Initiative. Palette taken from
the supplied logo, `cms/static/img/logo.svg`, which is exactly two colours:

| Colour | Role |
|---|---|
| `#068b45` green | the mark; fills and image placeholders |
| `#f5c22e` gold | CTA buttons and accents |

`#068b45` measures **4.39:1** on white — just under AA — so it is never used
for text. The text greens are that same hue darkened: `#046431` (links,
7.31:1), `#035028` (hover, 9.62:1), `#023e1f` (grounds, headings, body,
12.27:1). Gold is 1.66:1 on white and is therefore a background only, carrying
`#023e1f` text at 7.38:1.

The site header is white rather than a dark band: the logo's wordmark is green
and would disappear on a dark green ground. Hero, section headers and footer
carry the dark green.

### 6.2 Tokens

Tailwind v4, CSS-first in `cms/static/css/source.css` via `@theme`. Lighter
shades are alpha variants, so the compiled stylesheet holds six values —
the four greens, the gold, and `#e20505` for form errors (no brand colour
reads as an error, and signalling one by shape alone fails WCAG 1.4.1).

| Token | Value |
|---|---|
| `--color-brand-500` | `#068b45` |
| `--color-brand-600` | `#046431` |
| `--color-brand-700` | `#035028` |
| `--color-brand-900` | `#023e1f` |
| `--color-gold` | `#f5c22e` |
| `--color-error` | `#e20505` |

Placeholder images from `seed_demo_content` use `PALETTE` — the three greens.
They are the largest colour blocks on the page and must track the tokens.

### 6.2a Naming

Full name: **Africa Islamic Finance and Social Development Initiative**.
Short form (page titles, footer heading): **Africa Islamic Finance**.

The Django project package is still named `nurubank` from the original
scaffold. It is internal only and never surfaces to visitors; renaming it
touches every settings path, so it was left alone.

### 6.3 Accessibility floor (WCAG 2.2 AA)

Not optional, not deferred to a later task. Baked into the tasks that create the
component.

- Skip link to `#main` as the first focusable element.
- Every interactive control reachable and operable by keyboard; visible focus
  ring (`focus-visible:ring-2 ring-brand-700 ring-offset-2`).
- Hero carousel: `aria-roledescription="carousel"`, per-slide `aria-label`,
  labelled dot controls, autoplay pauses on hover and on focus, and is disabled
  entirely under `prefers-reduced-motion: reduce`.
- Dropdown nav: `aria-expanded`, `aria-controls`, Escape closes, focus returns to
  the trigger. Works without JS as a plain nested list.
- Every `ImageBlock` carries alt text or is explicitly marked decorative
  (Wagtail 8's `ImageBlock` enforces this at the form level).
- Forms: every field has a `<label>`; errors are associated via `aria-describedby`.

### 6.4 JavaScript

Alpine.js only, vendored into `cms/static/js/` from `node_modules` at build time.
No runtime CDN — a financial site does not load executable third-party script at
page load. Used for: mobile nav, dropdowns, accordion, carousel. No carousel
library; the carousel is CSS scroll-snap plus ~25 lines of Alpine.

## 7. Tech stack

| Concern | Choice | Note |
|---|---|---|
| Runtime | Python 3.13 (floor 3.12) | Wagtail 8 supports 3.10–3.14 |
| Framework | Django >=5.2,<6.2 | |
| CMS | Wagtail >=8.0,<9.0 | |
| Package manager | `uv` | already on the machine |
| DB | SQLite dev, PostgreSQL prod | `dj-database-url` reads `DATABASE_URL` |
| Static | WhiteNoise | no separate CDN in scope |
| CSS | Tailwind v4 via `@tailwindcss/cli` | npm, two devDependencies total |
| JS | Alpine.js 3, vendored | |
| Tests | pytest + pytest-django + `WagtailPageTestCase` | |

Custom `User`, `Image`, and `Document` models are declared in Task 1. They are
empty. This is the one place speculation is correct: swapping `AUTH_USER_MODEL`
or `WAGTAILIMAGES_IMAGE_MODEL` after content exists is a destructive migration,
so the knob is left in place on day one.

## 8. Repository layout

```
nurubank/
├── pyproject.toml            uv-managed Python deps + pytest config
├── package.json              @tailwindcss/cli + alpinejs, nothing else
├── manage.py
├── nurubank/                 project package
│   ├── settings/{base,dev,production}.py
│   ├── urls.py
│   └── wsgi.py
├── users/
│   └── models.py             User(AbstractUser)
├── cms/
│   ├── blocks.py             all StreamField blocks, one file
│   ├── settings.py           NavigationSettings, FooterSettings
│   ├── models/
│   │   ├── __init__.py       re-exports for the app registry
│   │   ├── media.py          CustomImage, Rendition, CustomDocument
│   │   ├── home.py           HomePage, HeroSlide
│   │   ├── standard.py       StandardPage
│   │   ├── products.py       ProductIndexPage, ProductPage
│   │   ├── news.py           NewsIndexPage, NewsPage
│   │   ├── careers.py        CareersPage, JobPage
│   │   ├── branches.py       BranchIndexPage, Branch
│   │   └── contact.py        ContactPage, ContactFormField
│   ├── management/commands/seed_demo_content.py
│   ├── static/{css,js}/
│   ├── templates/
│   │   ├── base.html
│   │   ├── partials/         header, footer, pagination
│   │   ├── blocks/           one template per block
│   │   └── cms/              one template per page model
│   └── tests/                one module per page model
└── docs/superpowers/{specs,plans}/
```

Models are split by domain rather than kept in one `models.py`: twelve models in
one file is ~500 lines and every edit touches the same file. Blocks stay in one
file because they are one cohesive vocabulary and are read together.

## 9. Testing strategy

TDD per task. Each task ends with a green test run and a commit.

- **Page models:** `WagtailPageTestCase` — `assertCanCreateAt`,
  `assertAllowedSubpageTypes`, `assertPageIsRoutable`. Cheap, catches tree
  misconfiguration, which is the most common Wagtail bug.
- **Blocks:** unit-render the block with a `StructValue`/`ListValue`; assert on
  output HTML. No page needed.
- **Views:** `self.client.get(page.url)` against real pages built with
  `parent.add_child(instance=...)`. No factory library.
- **Accessibility:** assertions on the specific attributes the spec requires
  (skip link href, `aria-expanded`, carousel `aria-roledescription`). Automated
  axe/pa11y is out of scope for this phase; the assertions guard regressions.
- **Final smoke test:** the seed command builds the full tree, then a test walks
  every live page and asserts HTTP 200. This is the test that catches a template
  that references a context variable no view provides.

## 10. Deployment (shape only, not built in this phase)

`production.py` reads `DATABASE_URL`, `SECRET_KEY`, `ALLOWED_HOSTS`,
`WAGTAILADMIN_BASE_URL` from the environment; WhiteNoise serves compressed,
hashed static files; media goes to local disk (swap for object storage when a
host is chosen). The `Dockerfile` generated by `wagtail start` is kept and
adjusted in Task 1 only enough to install via `uv`.

## 11. Deferred, with triggers

| Deferred | Add when |
|---|---|
| Site search | tree exceeds ~60 pages or analytics show search intent |
| `wagtail-localize` | a second language is actually commissioned |
| Object storage for media | media exceeds the host's disk or a second web node exists |
| Branch model promoted to a snippet | branches need their own URLs or reuse outside the index |
| A rates/tariff model | tariffs need programmatic querying rather than a table |
| Cookie consent | analytics or any non-essential cookie is introduced |
| CI pipeline | more than one person commits |
