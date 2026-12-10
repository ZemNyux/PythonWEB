from urllib.parse import urlparse, urlunparse
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from galaxy.models import Planet, Film, Starship, Vehicle, Species, Character

ROOT = "https://swapi.dev/api/"
CATALOGS = [(Planet,"planets"), (Film,"films"), (Starship,"starships"),
            (Vehicle,"vehicles"), (Species,"species"), (Character,"people")]

def resource_id(url):
    return int(urlparse(url).path.rstrip("/").split("/")[-1])

def safe_url(url):
    parsed = urlparse(url)
    if parsed.hostname != "swapi.dev" or not parsed.path.startswith("/api/"):
        raise ValueError("Unexpected SWAPI URL")
    return urlunparse(("https", "swapi.dev", parsed.path, "", parsed.query, ""))

def fetch_all(session, endpoint):
    url = ROOT + endpoint + "/"
    seen = set()
    result = []
    while url:
        url = safe_url(url)
        if url in seen:
            raise ValueError("Pagination loop")
        seen.add(url)
        response = session.get(url, timeout=(10, 30), allow_redirects=False)
        response.raise_for_status()
        page = response.json()
        result.extend(page["results"])
        url = page["next"]
    return result

def link_ids(urls):
    return [resource_id(url) for url in urls]

class Command(BaseCommand):
    help = "Імпортувати всі шість каталогів SWAPI (з пагінацією та зв'язками)"

    def add_arguments(self, parser):
        parser.add_argument("--if-empty", action="store_true",
                            help="Пропустити імпорт, якщо всі каталоги вже містять дані")

    def handle(self, *args, **options):
        if options["if_empty"] and all(model.objects.exists() for model, _ in CATALOGS):
            self.stdout.write("SWAPI catalogs already populated; skipping import.")
            return
        try:
            with requests.Session() as session:
                session.mount("https://", HTTPAdapter(max_retries=Retry(
                    total=2, backoff_factor=0.5, status_forcelist=[429, 500, 502, 503, 504],
                    allowed_methods=["GET"])))
                data = {model: fetch_all(session, endpoint) for model, endpoint in CATALOGS}
            if any(not rows for rows in data.values()):
                raise ValueError("SWAPI returned an empty catalog")
            with transaction.atomic():
                for model, records in data.items():
                    field_names = [f.name for f in model._meta.fields
                                   if f.get_internal_type() == "CharField"]
                    for row in records:
                        defaults = {name: str(row.get(name) or "") for name in field_names}
                        defaults.update(source_url=safe_url(row["url"]), raw=row)
                        model.objects.update_or_create(swapi_id=resource_id(row["url"]), defaults=defaults)
                for row in data[Film]:
                    film = Film.objects.get(pk=resource_id(row["url"]))
                    film.planets.set(Planet.objects.filter(pk__in=link_ids(row.get("planets", []))))
                for row in data[Character]:
                    person = Character.objects.get(pk=resource_id(row["url"]))
                    person.homeworld = Planet.objects.filter(pk=resource_id(row["homeworld"])).first() if row.get("homeworld") else None
                    person.save(update_fields=["homeworld"])
                    for field, model in [("films", Film), ("starships", Starship), ("vehicles", Vehicle), ("species", Species)]:
                        getattr(person, field).set(model.objects.filter(pk__in=link_ids(row.get(field, []))))
            for model, rows in data.items():
                self.stdout.write(self.style.SUCCESS(f"{model.__name__}: {len(rows)}"))
        except (requests.RequestException, ValueError, KeyError, TypeError) as exc:
            raise CommandError(f"SWAPI import failed: {exc}") from exc
