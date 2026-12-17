#!/bin/sh
# Replace the Docker deployment's content with content.json + media.tar.gz
# from export_content.sh. Run from the project root with the stack up.
set -eu

for f in content.json media.tar.gz; do
  [ -f "$f" ] || { echo "Missing $f (run export_content.sh and copy it here)." >&2; exit 1; }
done

printf "This DELETES all content in the deployment's database and replaces it. Continue? [y/N] "
read -r answer
[ "$answer" = "y" ] || { echo "Aborted."; exit 1; }

# Flush first: Wagtail's migrations create a default page that clashes with ours.
docker compose exec -T web python manage.py flush --noinput
docker compose exec -T web python manage.py loaddata --format=json - < content.json

# Unpacked by the app user, so it can still write new image renditions.
docker compose exec -T web tar -xzf - -C /app/media < media.tar.gz

docker compose exec -T web python manage.py update_index
docker compose exec -T web python manage.py rebuild_references_index

echo "Imported. Delete content.json and media.tar.gz from this machine."
