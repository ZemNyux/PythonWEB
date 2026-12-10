from django.db import models

class CatalogRecord(models.Model):
    swapi_id = models.PositiveIntegerField(primary_key=True)
    source_url = models.URLField(max_length=300)
    raw = models.JSONField(default=dict, blank=True)

    class Meta:
        abstract = True

class Planet(CatalogRecord):
    name = models.CharField(max_length=250, blank=True)
    climate = models.CharField(max_length=250, blank=True)
    terrain = models.CharField(max_length=250, blank=True)
    population = models.CharField(max_length=250, blank=True)
    diameter = models.CharField(max_length=250, blank=True)
    rotation_period = models.CharField(max_length=250, blank=True)
    orbital_period = models.CharField(max_length=250, blank=True)
    surface_water = models.CharField(max_length=250, blank=True)
    gravity = models.CharField(max_length=250, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

class Film(CatalogRecord):
    title = models.CharField(max_length=250, blank=True)
    episode_id = models.CharField(max_length=250, blank=True)
    release_date = models.CharField(max_length=250, blank=True)
    director = models.CharField(max_length=250, blank=True)
    producer = models.CharField(max_length=250, blank=True)
    planets = models.ManyToManyField(Planet, blank=True, related_name="film_records")
    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title

class Starship(CatalogRecord):
    name = models.CharField(max_length=250, blank=True)
    model = models.CharField(max_length=250, blank=True)
    manufacturer = models.CharField(max_length=250, blank=True)
    cost_in_credits = models.CharField(max_length=250, blank=True)
    length = models.CharField(max_length=250, blank=True)
    max_atmosphering_speed = models.CharField(max_length=250, blank=True)
    hyperdrive_rating = models.CharField(max_length=250, blank=True)
    passengers = models.CharField(max_length=250, blank=True)
    cargo_capacity = models.CharField(max_length=250, blank=True)
    crew = models.CharField(max_length=250, blank=True)
    starship_class = models.CharField(max_length=250, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

class Vehicle(CatalogRecord):
    name = models.CharField(max_length=250, blank=True)
    model = models.CharField(max_length=250, blank=True)
    manufacturer = models.CharField(max_length=250, blank=True)
    cost_in_credits = models.CharField(max_length=250, blank=True)
    length = models.CharField(max_length=250, blank=True)
    max_atmosphering_speed = models.CharField(max_length=250, blank=True)
    passengers = models.CharField(max_length=250, blank=True)
    cargo_capacity = models.CharField(max_length=250, blank=True)
    crew = models.CharField(max_length=250, blank=True)
    vehicle_class = models.CharField(max_length=250, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

class Species(CatalogRecord):
    name = models.CharField(max_length=250, blank=True)
    classification = models.CharField(max_length=250, blank=True)
    designation = models.CharField(max_length=250, blank=True)
    average_height = models.CharField(max_length=250, blank=True)
    average_lifespan = models.CharField(max_length=250, blank=True)
    language = models.CharField(max_length=250, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

class Character(CatalogRecord):
    name = models.CharField(max_length=250, blank=True)
    height = models.CharField(max_length=250, blank=True)
    mass = models.CharField(max_length=250, blank=True)
    birth_year = models.CharField(max_length=250, blank=True)
    gender = models.CharField(max_length=250, blank=True)
    eye_color = models.CharField(max_length=250, blank=True)
    hair_color = models.CharField(max_length=250, blank=True)
    skin_color = models.CharField(max_length=250, blank=True)
    films = models.ManyToManyField(Film, blank=True, related_name="character_records")
    starships = models.ManyToManyField(Starship, blank=True, related_name="character_records")
    vehicles = models.ManyToManyField(Vehicle, blank=True, related_name="character_records")
    species = models.ManyToManyField(Species, blank=True, related_name="character_records")
    homeworld = models.ForeignKey(Planet, null=True, blank=True, on_delete=models.SET_NULL, related_name="residents")
    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

class Observation(models.Model):
    class Status(models.TextChoices):
        OBSERVED = "observed", "Ручне спостереження"
        DEMO = "demo", "Демонстраційні дані"
    class Action(models.TextChoices):
        ROAR = "roar", "Рик Чубакки"
        SWING = "swing", "Змах мечем Люка"
        QUOTE = "quote", "Репліка Вейдера"
        LIGHTNING = "lightning", "Блискавка Палпатіна"
    action = models.CharField(max_length=16, choices=Action.choices)
    character = models.ForeignKey(Character, on_delete=models.PROTECT)
    film = models.ForeignKey(Film, on_delete=models.PROTECT)
    planet = models.ForeignKey(Planet, on_delete=models.PROTECT, null=True, blank=True)
    count = models.PositiveIntegerField()
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.OBSERVED)
    evidence = models.TextField(help_text="Версія фільму, час сцени, метод підрахунку")
    source_url = models.URLField(blank=True)

    def clean(self):
        from django.core.exceptions import ValidationError
        ids = {"roar": 13, "swing": 1, "quote": 4, "lightning": 21}
        if self.character_id != ids.get(self.action):
            raise ValidationError({"character": "Персонаж не відповідає дії."})
        if self.action == "roar" and not self.planet_id:
            raise ValidationError({"planet": "Вкажіть планету."})
        if not self.evidence.strip():
            raise ValidationError({"evidence": "Вкажіть джерело і метод."})
