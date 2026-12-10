from django.contrib import admin
from .models import Character, Planet, Film, Starship, Vehicle, Species, Observation
admin.site.register([Character, Planet, Film, Starship, Vehicle, Species, Observation])
