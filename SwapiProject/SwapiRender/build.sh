#!/usr/bin/env bash
set -euo pipefail
python -m pip install -r requirements.txt
python manage.py check
python manage.py collectstatic --noinput
python manage.py migrate --noinput
python manage.py import_swapi --if-empty
# Optional admin bootstrap: all credentials come from Render environment.
if [[ -n "${DJANGO_SUPERUSER_USERNAME:-}" && -n "${DJANGO_SUPERUSER_PASSWORD:-}" ]]; then
    python manage.py shell -c 'import os; from django.contrib.auth import get_user_model; User = get_user_model(); name = os.environ["DJANGO_SUPERUSER_USERNAME"]; User.objects.filter(username=name).exists() or User.objects.create_superuser(name, os.environ.get("DJANGO_SUPERUSER_EMAIL", ""), os.environ["DJANGO_SUPERUSER_PASSWORD"])'
fi
