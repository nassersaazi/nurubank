# Nuru Microfinance Bank — website

A Wagtail site for a **fictional** microfinance bank. All body copy is lorem
ipsum. Nothing here is a financial offer and no real institution is named.

## Run it

    uv sync
    npm install
    npm run build
    uv run python manage.py migrate
    uv run python manage.py seed_demo_content --fresh
    uv run python manage.py createsuperuser
    uv run python manage.py runserver

## Develop

    npm run css:watch          # rebuild Tailwind on template changes
    uv run pytest              # run the test suite

## Docs

- Design and architecture: `docs/superpowers/specs/2026-09-09-nuru-microfinance-site.md`
- Implementation plan: `docs/superpowers/plans/2026-09-09-nuru-microfinance-site.md`

## Before this ever goes near a real brand

Read spec section 3. The demo banner in `cms/templates/partials/demo_banner.html`
stays until there is a real licensed institution behind the site.
