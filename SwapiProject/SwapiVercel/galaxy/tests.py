from unittest.mock import patch
from django.test import TestCase
from django.core.management import call_command
from django.core.management.base import CommandError
from .analytics import analytics, number, gravity, birth
from .models import Character, Planet, Film, Starship, Species, Vehicle

class AnalyticsTests(TestCase):
    def setUp(self):
        self.p = Planet.objects.create(swapi_id=1,name="Tatooine",diameter="100",population="1000",gravity="1 standard",source_url="https://swapi.dev/api/planets/1/")
        self.c = Character.objects.create(swapi_id=1,name="Luke",height="172",mass="77",birth_year="19BBY",homeworld=self.p,source_url="https://swapi.dev/api/people/1/")
        Character.objects.create(swapi_id=2,name="Unknown",height="unknown",mass="n/a",source_url="https://swapi.dev/api/people/2/")
        for i, rating in enumerate(["2.0","0.5"],1):
            Starship.objects.create(swapi_id=i,name=f"Ship {i}",hyperdrive_rating=rating,source_url=f"https://swapi.dev/api/starships/{i}/")
    def test_all_twenty_metrics(self):
        cards = {card["key"]:card for card in analytics()}
        self.assertEqual(len(cards),20)
        self.assertEqual(cards["height"]["known_count"],1)
        self.assertEqual(cards["height"]["leader"]["value"],172)
        self.assertEqual(cards["homeworld"]["leader"]["value"],1)
        self.assertEqual(cards["hyperdrive"]["leader"]["value"],0.5)
        self.assertEqual(cards["birth"]["leader"]["value"],-19)
    def test_parsing(self):
        self.assertIsNone(number("unknown"))
        self.assertIsNone(number("NaN"))
        self.assertEqual(number("1,000"),1000)
        self.assertEqual(gravity("1 standard"),1)
        self.assertIsNone(gravity("1 (surface), 0.5 (clouds)"))
        self.assertEqual(birth("5ABY"),5)
    def test_routes(self):
        for url in ["/","/api/","/api/characters/","/api/planets/","/api/films/","/api/starships/","/api/vehicles/","/api/species/","/api/analytics/","/api/analytics/height/","/api/analytics/gravity/","/api/observations/","/api/stats/"]:
            self.assertEqual(self.client.get(url,HTTP_HOST="localhost").status_code,200,url)
        self.assertEqual(self.client.get("/api/analytics/nope/",HTTP_HOST="localhost").status_code,404)
    def test_healthcheck(self):
        response = self.client.get("/healthz/", HTTP_HOST="localhost")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    @patch("galaxy.management.commands.import_swapi.fetch_all")
    def test_import_if_empty_skips_populated_catalogs(self, mocked):
        Film.objects.create(swapi_id=1, title="Film", source_url="https://swapi.dev/api/films/1/")
        Vehicle.objects.create(swapi_id=1, name="Vehicle", source_url="https://swapi.dev/api/vehicles/1/")
        Species.objects.create(swapi_id=1, name="Species", source_url="https://swapi.dev/api/species/1/")
        call_command("import_swapi", "--if-empty")
        mocked.assert_not_called()

    @patch("galaxy.management.commands.import_swapi.fetch_all", side_effect=ValueError("offline"))
    def test_failed_import_keeps_data(self, mocked):
        with self.assertRaises(CommandError):
            call_command("import_swapi")
        self.assertEqual(Character.objects.count(),2)
