# Front-end assets: Tailwind CSS and Alpine are build artifacts, not in git.
FROM node:22-slim AS assets
WORKDIR /src
COPY package.json package-lock.json ./
RUN npm ci
COPY cms ./cms
RUN npm run build


FROM python:3.13-slim

COPY --from=ghcr.io/astral-sh/uv:0.11 /uv /bin/uv

ENV PYTHONUNBUFFERED=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    PATH="/opt/venv/bin:$PATH" \
    DJANGO_SETTINGS_MODULE=nurubank.settings.production

WORKDIR /app

# Dependencies first, so code changes don't reinstall them.
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

COPY . .
COPY --from=assets /src/cms/static/css/app.css cms/static/css/app.css
COPY --from=assets /src/cms/static/js/alpine.js cms/static/js/alpine.js

# Production settings demand these env vars at import; collectstatic needs none
# of their real values. source.css is Tailwind input, not something to serve,
# and its @import "tailwindcss" breaks the manifest storage's CSS rewriting.
RUN SECRET_KEY=build ALLOWED_HOSTS=build CSRF_TRUSTED_ORIGINS=https://build \
    python manage.py collectstatic --noinput --ignore source.css

# media/ exists in the image so a fresh volume mounted there inherits the owner.
RUN useradd --create-home app && mkdir -p media && chown app media
USER app

EXPOSE 8000

# ponytail: migrating on start is fine for one web container; move it to a
# release step if this ever runs more than one replica.
CMD ["sh", "-c", "python manage.py migrate --noinput && exec gunicorn nurubank.wsgi -b 0.0.0.0:8000 --workers 3 --access-logfile -"]
