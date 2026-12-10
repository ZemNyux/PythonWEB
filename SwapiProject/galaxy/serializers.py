from rest_framework import serializers
from .models import Planet, Film, Starship, Vehicle, Species, Character, Observation

class PlanetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Planet
        exclude = ["raw"]

class FilmSerializer(serializers.ModelSerializer):
    class Meta:
        model = Film
        exclude = ["raw"]

class StarshipSerializer(serializers.ModelSerializer):
    class Meta:
        model = Starship
        exclude = ["raw"]

class VehicleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicle
        exclude = ["raw"]

class SpeciesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Species
        exclude = ["raw"]

class CharacterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Character
        exclude = ["raw"]

class ObservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Observation
        fields = "__all__"

class AnalyticsSerializer(serializers.Serializer):
    key = serializers.CharField()
    group = serializers.CharField()
    title = serializers.CharField()
    detail = serializers.CharField()
    unit = serializers.CharField()
    rows = serializers.ListField(child=serializers.DictField())
    known_count = serializers.IntegerField()
    leader = serializers.DictField(allow_null=True)
    lowest = serializers.DictField(allow_null=True)
    extra = serializers.CharField(allow_null=True)
