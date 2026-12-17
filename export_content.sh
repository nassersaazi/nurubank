#!/bin/sh
# Export this machine's site content (database + uploaded media) for
# import_content.sh on a server. Run from the project root.
#
# Excluded: tables the server rebuilds itself, plus two that break the import:
# pagelogentry (history rows pointing at deleted pages) and wagtailsearch
# (holds a SQLite-only table Postgres rejects). No --natural-primary: it
# crashes on Wagtail's root collection, and the import flushes first anyway.
set -eu

uv run python manage.py dumpdata --natural-foreign --indent 2 \
  -e contenttypes -e auth.permission -e sessions -e admin.logentry \
  -e wagtailsearch -e wagtailcore.referenceindex -e wagtailcore.pagelogentry \
  -o content.json

tar -C media -czf media.tar.gz .

echo "Wrote content.json and media.tar.gz."
echo "content.json includes admin users (hashed passwords): delete both files once imported."
