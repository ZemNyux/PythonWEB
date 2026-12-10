# ⚙️ ViewSets + Routers — CRUD на автопілоті

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.x-092E20?logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django%20REST%20Framework-ViewSets%20%2B%20Routers-A30000)
![Status](https://img.shields.io/badge/статус-✅%20приклад%20коду-success)

## 🎓 Що це за урок

> **PROBLEM:** є певна сутність БД — і для неї треба зробити купу функцій-контролерів
> для КРУД-операцій: повернути всі об'єкти, повернути один запис, створити,
> змінити, оновити, видалити...

Це розв'язок цієї проблеми: **ModelViewSet** дає мінімум 5 стандартних дій
за спадкуванням (їх не треба писати руками), а **DefaultRouter** сам формує
шляхи до ендпоінтів на основі назви класу.

| | Було (function-based) | Стало (ViewSet + Router) |
|---|---|---|
| Контролери CRUD | 5 функцій на модель | 1 клас на ~4 рядки |
| URL-и | ~56 рядків прописані вручну | 1 рядок `router.register()` |

## 🧩 Як це працює

```python
# api/views.py
from rest_framework.viewsets import ModelViewSet

class ArtistViewSet(ModelViewSet):
    queryset = Artist.objects.all()
    serializer_class = ArtistSerializer
    permission_classes = [AllowAny]
```

```python
# api/urls.py
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'artists', ArtistViewSet, basename='artist')
router.register(r'albums', AlbumViewSet, basename='album')
router.register(r'tracks', TrackViewSet, basename='track')
router.register(r'genres', GenreViewSet, basename='genre')

urlpatterns = [path('', include(router.urls))]
```

## 📊 Що router автоматично створив

| Метод | Шлях | Дія ViewSet |
|---|---|---|
| GET | `/api/v1/artists/` | list |
| POST | `/api/v1/artists/` | create |
| GET | `/api/v1/artists/{id}/` | retrieve |
| PUT / PATCH | `/api/v1/artists/{id}/` | update / partial_update |
| DELETE | `/api/v1/artists/{id}/` | destroy |

*Albums / Tracks / Genres — так само.*

## 💡 Фішки в коді

- **`get_serializer_class()`** — різні серіалізатори для різних дій:
  `list`/`retrieve` отримують важкий nested READ-серіалізатор,
  `create`/`update` — легкий WRITE-серіалізатор на ID.
- **`select_related`** — оптимізація для ForeignKey (JOIN в одному запиті).
- **`prefetch_related`** — оптимізація для ManyToManyField (окремий запит + кеш).
- **`permission_classes = [AllowAny]`** — читання відкрито всім,
  запис у реальних проєктах закривають (`IsAdminUser` тощо).

## 📁 Файли

| Файл | Що там |
|---|---|
| `different files.py` | конспект: `api/views.py` + `api/urls.py` з живими коментарями |
| `README.md` | цей файл |

![порівняння](https://github.com/user-attachments/assets/c5a8ee10-b53b-4c6b-b2b1-a17047562e04)

## 🔗 Пов'язані уроки

| Урок | Тема |
|---|---|
| [django_drf1](../django_drf1/) | перші ендпоінти DRF (`@api_view`) |
| [django_drf2](../django_drf2/) | function-based REST API, усе руками |
| [django_drf3](../django_drf3/) | той самий API, доведений до ладу + seed з Deezer |
| [django_drf5_serializers_validation](../django_drf5_serializers_validation/) | серіалізатори та валідація |
| [throttling example](../throttling%20example/) | обмеження кількості запитів |
