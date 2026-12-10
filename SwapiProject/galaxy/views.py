from django.views.generic import TemplateView
from django.db.models import Sum
from rest_framework import filters, viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.exceptions import NotFound
from .models import Planet, Film, Starship, Vehicle, Species, Character, Observation
from .serializers import PlanetSerializer, FilmSerializer, StarshipSerializer, VehicleSerializer, SpeciesSerializer, CharacterSerializer, ObservationSerializer, AnalyticsSerializer
from .analytics import analytics, gravity_worlds

class DashboardView(TemplateView):
    template_name = "galaxy/dashboard.html"
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(cards=analytics(), worlds=gravity_worlds(), catalogs=[
            {"name":"Персонажі","count":Character.objects.count(),"url":"characters"},
            {"name":"Планети","count":Planet.objects.count(),"url":"planets"},
            {"name":"Фільми","count":Film.objects.count(),"url":"films"},
            {"name":"Кораблі","count":Starship.objects.count(),"url":"starships"},
            {"name":"Транспорт","count":Vehicle.objects.count(),"url":"vehicles"},
            {"name":"Види","count":Species.objects.count(),"url":"species"}])
        return context

class PlanetViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Planet.objects.all()
    serializer_class = PlanetSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["name"]

class FilmViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Film.objects.all()
    serializer_class = FilmSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["title"]

class StarshipViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Starship.objects.all()
    serializer_class = StarshipSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["name"]

class VehicleViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["name"]

class SpeciesViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Species.objects.all()
    serializer_class = SpeciesSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["name"]

class CharacterViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Character.objects.all()
    serializer_class = CharacterSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["name"]

class ObservationViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Observation.objects.all().order_by("id")
    serializer_class = ObservationSerializer
    def get_queryset(self):
        qs = super().get_queryset()
        for field in ("status", "action"):
            if value := self.request.query_params.get(field):
                qs = qs.filter(**{field: value})
        return qs

class StatsViewSet(viewsets.ViewSet):
    def list(self, request):
        return Response(list(Observation.objects.values("action","status").annotate(total=Sum("count")).order_by("action","status")))

class AnalyticsViewSet(viewsets.ViewSet):
    def list(self, request):
        return Response(AnalyticsSerializer(analytics(), many=True).data)
    def retrieve(self, request, pk=None):
        for card in analytics():
            if card["key"] == pk:
                return Response(AnalyticsSerializer(card).data)
        raise NotFound()
    @action(detail=False)
    def gravity(self, request):
        return Response(gravity_worlds())
