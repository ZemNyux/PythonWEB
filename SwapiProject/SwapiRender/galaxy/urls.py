from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register("planets", views.PlanetViewSet)
router.register("films", views.FilmViewSet)
router.register("starships", views.StarshipViewSet)
router.register("vehicles", views.VehicleViewSet)
router.register("species", views.SpeciesViewSet)
router.register("characters", views.CharacterViewSet)
router.register("analytics", views.AnalyticsViewSet, basename="analytics")
router.register("observations", views.ObservationViewSet)
router.register("stats", views.StatsViewSet, basename="stats")
urlpatterns = [path("", views.DashboardView.as_view(), name="dashboard"), path("api/", include(router.urls))]
