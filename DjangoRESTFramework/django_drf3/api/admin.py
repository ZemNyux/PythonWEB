# python manage.py createsuperuser
# http://localhost:63786/admin/

from django.contrib import admin
from django.utils.html import format_html
from .models import Artist, Album, Track, Genre


@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ['name', 'country', 'image_preview', 'created_at']
    list_filter = ['country']
    search_fields = ['name', 'bio']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_at', 'updated_at', 'image_preview']
    fieldsets = (
        ('Основная информация', {'fields': ('name', 'slug', 'bio', 'country')}),
        ('Изображение', {'fields': ('image', 'image_preview')}),
        ('Даты', {'fields': ('created_at', 'updated_at')}),
    )

    @admin.display(description='Фото')
    def image_preview(self, obj):
        if obj and obj.image:
            return format_html('<img src="{}" style="max-height: 80px; max-width: 120px;" />', obj.image.url)
        return 'Нет изображения'



class TrackInline(admin.TabularInline):
    model = Track
    extra = 0
    fields = ['track_number', 'title', 'duration', 'is_explicit']
    show_change_link = True


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ['title', 'artist', 'release_date', 'cover_preview']
    list_filter = ['release_date', 'genres']
    search_fields = ['title', 'artist__name']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['created_at', 'updated_at', 'cover_preview']
    filter_horizontal = ['genres']
    inlines = [TrackInline]

    fieldsets = (
        ('Основная информация', {'fields': ('title', 'slug', 'artist', 'release_date', 'genres')}),
        ('Обложка', {'fields': ('cover', 'cover_preview')}),
        ('Даты', {'fields': ('created_at', 'updated_at')}),
    )

    @admin.display(description='Обложка')
    def cover_preview(self, obj):
        if obj and obj.cover:
            return format_html('<img src="{}" style="max-height: 100px; max-width: 100px;" />', obj.cover.url)
        return 'Нет обложки'


@admin.register(Track)
class TrackAdmin(admin.ModelAdmin):
    list_display = ['title', 'album', 'track_number', 'get_duration_display', 'is_explicit', 'file']
    list_filter = ['is_explicit', 'genres', 'artists']
    search_fields = ['title', 'artists__name', 'album__title']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['created_at', 'updated_at']
    filter_horizontal = ['artists', 'genres']


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}


# запустити, перевірити (інтерфейс адмінки буде англійською)