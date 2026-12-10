from ninja import Schema
from datetime import date
from typing import Optional

# ====================== ВИКОНАВЦІ ======================

class ArtistListSchema(Schema):
    id: int # схеми надають можливість вказувати типи даних для полів, що допомагає з валідацією та автодоповненням 
    name: str
    slug: str
    country: str
    image: Optional[str] = None

class ArtistDetailSchema(Schema):
    id: int
    name: str
    slug: str
    bio: str
    country: str
    image: Optional[str] = None
    created_at: date # або datetime якщо є час

class ArtistUpdateSchema(Schema):
    name: Optional[str] = None
    bio: Optional[str] = None
    country: Optional[str] = None

class ArtistCreateSchema(Schema):
    name: str
    bio: str = ''
    country: str = ''

# ====================== АЛЬБОМИ ======================

class AlbumListSchema(Schema):
    id: int
    title: str
    artist: str
    release_date: date

class AlbumDetailSchema(Schema):
    id: int
    title: str
    artist: str
    release_date: date
    cover: Optional[str] = None

# ====================== ТРЕКИ ======================

class TrackShortSchema(Schema):
    id: int
    title: str
    duration: str

class TrackAlbumSchema(Schema):
    id: int
    title: str
    track_number: int
    duration: str

class TrackListSchema(Schema):
    id: int
    title: str
    artists: list[str]
    album: Optional[str] = None
    duration: str

class TrackDetailSchema(Schema):
    id: int
    title: str
    artists: list[str]
    album: Optional[str] = None
    duration: str
    is_explicit: bool
    lyrics: Optional[str] = None

class TrackArtistSchema(Schema):
    id: int
    title: str
    artists: list[str]

# ====================== ЖАНРИ ======================

class GenreSchema(Schema):
    id: int
    name: str
    slug: str