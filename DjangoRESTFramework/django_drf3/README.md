# Django REST Framework 3

This project exposes a browsable API for artists, albums, and tracks.

## Setup and run

From the repository root:

```powershell
uv sync --locked --project DjangoRESTFramework/django_drf3
uv run --locked --project DjangoRESTFramework/django_drf3 python DjangoRESTFramework/django_drf3/manage.py check
uv run --locked --project DjangoRESTFramework/django_drf3 python DjangoRESTFramework/django_drf3/manage.py migrate
uv run --locked --project DjangoRESTFramework/django_drf3 python DjangoRESTFramework/django_drf3/manage.py runserver
```

The database schema is created by the checked-in migrations; run `migrate` before opening the API. The optional `seed` management command fetches sample data from Deezer and requires network access.
