from ninja import NinjaAPI
from ninja.security import django_auth
from django.shortcuts import get_object_or_404
from django.http import Http404

from .models import Artist, Album, Track, Genre
from .schemas import (
    ArtistListSchema, ArtistDetailSchema, ArtistCreateSchema, ArtistUpdateSchema,
    AlbumListSchema, AlbumDetailSchema,
    TrackShortSchema, TrackAlbumSchema, TrackListSchema, TrackDetailSchema, TrackArtistSchema,
    GenreSchema, TrackArtistSchema,
)

api = NinjaAPI(version='1.0')


# ====================== ВИКОНАВЦІ ======================

@api.get('/artists/', response=list[ArtistListSchema])
def artist_list(request):
    return [
        {**a.__dict__, 'image': a.image.url if a.image else None}
        for a in Artist.objects.all()
    ]


@api.get('/artists/{pk}/', response=ArtistDetailSchema)
def artist_detail(request, pk: int):
    artist = get_object_or_404(Artist, pk=pk)
    return {
        **artist.__dict__,
        'image': artist.image.url if artist.image else None,
    }


@api.post('/artists/{pk}/', auth=django_auth, response=dict)
def artist_update(request, pk: int, payload: ArtistUpdateSchema):
    if not request.user.is_staff:
        return api.create_response(request, {"detail": "Доступ заборонено"}, status=403)
    artist = get_object_or_404(Artist, pk=pk)
    for attr, value in payload.dict(exclude_none=True).items():
        setattr(artist, attr, value)
    artist.save()
    return {"detail": "Виконавця оновлено"}


@api.post('/artists/', auth=django_auth, response={201: ArtistDetailSchema})
def artist_create(request, payload: ArtistCreateSchema):
    if not request.user.is_staff:
        return api.create_response(request, {"detail": "Доступ заборонено"}, status=403)
    artist = Artist.objects.create(**payload.dict())
    return 201, artist


@api.get('/artists/{pk}/albums/', response=list[AlbumListSchema])
def artist_albums(request, pk: int):
    artist = get_object_or_404(Artist, pk=pk)
    return [
        {**album.__dict__, 'artist': artist.name}
        for album in artist.albums.all()
    ]


@api.get('/artists/{pk}/tracks/', response=list[TrackShortSchema])
def artist_tracks(request, pk: int):
    artist = get_object_or_404(Artist, pk=pk)
    return [
        {'id': t.id, 'title': t.title, 'duration': t.get_duration_display()}
        for t in artist.tracks.all()
    ]


# ====================== АЛЬБОМИ ======================

@api.get('/albums/', response=list[AlbumListSchema])
def album_list(request):
    return [
        {**a.__dict__, 'artist': a.artist.name}
        for a in Album.objects.select_related('artist').all()
    ]


@api.get('/albums/{pk}/', response=AlbumDetailSchema)
def album_detail(request, pk: int):
    album = get_object_or_404(Album, pk=pk)
    return {
        **album.__dict__,
        'artist': album.artist.name,
        'cover': album.cover.url if album.cover else None,
    }


@api.get('/albums/{pk}/tracks/', response=list[TrackAlbumSchema])
def album_tracks(request, pk: int):
    album = get_object_or_404(Album, pk=pk)
    return [
        {'id': t.id, 'title': t.title, 'track_number': t.track_number, 'duration': t.get_duration_display()}
        for t in album.tracks.all()
    ]


# ====================== ТРЕКИ ======================

@api.get('/tracks/', response=list[TrackListSchema])
def track_list(request):
    tracks = Track.objects.select_related('album').prefetch_related('artists').all()
    return [
        {
            'id': t.id,
            'title': t.title,
            'artists': [a.name for a in t.artists.all()],
            'album': t.album.title if t.album else None,
            'duration': t.get_duration_display(),
        }
        for t in tracks
    ]


@api.get('/tracks/{pk}/', response=TrackDetailSchema)
def track_detail(request, pk: int):
    track = get_object_or_404(Track, pk=pk)
    return {
        'id': track.id,
        'title': track.title,
        'artists': [a.name for a in track.artists.all()],
        'album': track.album.title if track.album else None,
        'duration': track.get_duration_display(),
        'is_explicit': track.is_explicit,
        'lyrics': track.lyrics,
    }


# ====================== ЖАНРИ ======================

@api.get('/genres/', response=list[GenreSchema])
def genre_list(request):
    return Genre.objects.all()


@api.get('/genres/{pk}/tracks/', response=list[TrackArtistSchema])
def genre_tracks(request, pk: int):
    genre = get_object_or_404(Genre, pk=pk)
    return [
        {
            'id': t.id,
            'title': t.title,
            'artists': [a.name for a in t.artists.all()],
        }
        for t in genre.tracks.all()
    ]