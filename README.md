# Africa Islamic Finance and Social Development Initiative — website

A Wagtail site for the Africa Islamic Finance and Social Development
Initiative. All body copy is still placeholder lorem ipsum; the banner in
`cms/templates/partials/demo_banner.html` says so and should come out once
real copy lands.

Brand colours come from `cms/static/img/logo.svg` — green `#068b45`, gold
`#f5c22e`. See the spec for why the text greens are darker.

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

## Branches

`master` is the current brand; `develop` holds the earlier blue palette.

Each branch gets its own SQLite file (`db.<branch>.sqlite3`), so content
survives a switch. The compiled CSS does not — it is a gitignored build
artifact, so rebuild it after switching:

    git switch develop
    npm run css

A branch you have never run before needs its database created once:

    uv run python manage.py migrate
    uv run python manage.py seed_demo_content --fresh

Set `DATABASE_URL` to override the per-branch default.

## Docs

- Design and architecture: `docs/superpowers/specs/2026-09-09-nuru-microfinance-site.md`
- Implementation plan: `docs/superpowers/plans/2026-09-09-nuru-microfinance-site.md`

## Before launch

Replace the lorem ipsum, then remove the preview banner in
`cms/templates/partials/demo_banner.html`.
