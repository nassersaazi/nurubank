#!/usr/bin/env bash
# Ship code to the server: run there as `sudo ./deploy.sh`.
# Content is never shipped: the server's database is the source of truth, edited at /admin.
set -euo pipefail
cd "$(dirname "$0")"
export PATH="/root/.local/bin:$PATH"
set -a; . ./.env; set +a  # same settings as the service (EnvironmentFile)

git pull --ff-only
uv sync --frozen --no-dev
npm ci --silent && npm run build --silent
uv run --no-sync python manage.py migrate --noinput
uv run --no-sync python manage.py collectstatic --noinput --ignore source.css
systemctl restart nurubank
echo "deployed $(git rev-parse --short HEAD)"
