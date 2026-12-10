# 🎵 django_drf2 — перший повноцінний REST API

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.x-092E20?logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django%20REST%20Framework-function%20based%20views-A30000)
![Status](https://img.shields.io/badge/статус-✅%20музичний%20каталог-success)

## 🎓 Що це за урок

Перший справжній REST API на function-based views: музичний каталог
з чотирьох моделей. Серіалізаторів ще немає — JSON збирається
**вручну** словниками, щоб добре відчути, що саме потім автоматизують
серіалізатори ([drf5](../django_drf5_serializers_validation/))
та ViewSets ([ViewSets + Routers](../ViewSets%20%2B%20Routers/)).

Поруч лежить `app/` — класичний Django-застосунок із шаблонами та формами
(фронтенд для наповнення контенту), а `api/` — вже чистий JSON-бекенд.

## 🗃️ Моделі

| Модель | Зв'язки |
|---|---|
| `Artist` | виконавець: name, slug, bio, country, image |
| `Genre` | жанр: name, slug, description |
| `Album` | FK → Artist, M2M → Genre, обкладинка, дата виходу |
| `Track` | FK → Album, M2M → Artist, M2M → Genre, аудіофайл, тривалість, текст |

У всіх моделей — автогенерація унікального **slug** через
`generate_unique_slug()` у `save()`.

## 🔌 Ендпоінти (13 штук, усі прописані руками)

| Метод | Шлях | Що робить |
|---|---|---|
| GET | `/api/artists/` | список виконавців |
| POST | `/api/artists/create/` | створення (тільки адмін) |
| GET / POST | `/api/artists/{id}/` | деталей / оновлення (POST — тільки адмін) |
| GET | `/api/artists/{id}/albums/` | альбоми виконавця |
| GET | `/api/artists/{id}/tracks/` | треки виконавця |
| GET | `/api/albums/` | список альбомів |
| GET | `/api/albums/{id}/` | деталей альбому |
| GET | `/api/albums/{id}/tracks/` | треки альбому |
| GET | `/api/tracks/` | список треків |
| GET | `/api/tracks/{id}/` | деталей треку |
| GET | `/api/genres/` | список жанрів |
| GET | `/api/genres/{id}/tracks/` | треки жанру |

## 🧠 Головне з уроку

```python
@api_view(['GET'])
def artist_list(request):
    artists = Artist.objects.all()
    data = [{
        'id': a.id, 'name': a.name, 'slug': a.slug,
        'country': a.country,
        'image': a.image.url if a.image else None,
    } for a in artists]
    return Response(data) # ось такий ось ручний серіалізатор :)
```

- **`get_object_or_404`** — об'єкт не знайдено → автоматичний 404.
- **`IsAdminUser`** — запис у каталог тільки для адміністратора,
  читання відкрите всім.
- **`select_related`** для FK і **`prefetch_related`** для M2M —
  без них список треків метає по N+1 запитів у базу.
- ручні словники доводиться підтримувати руками: додамо поле в модель —
  не забудь додати його в кожну функцію-контролер (це і є головний біль,
  який потім знімають серіалізатори).

## 🚀 Запуск

```bash
python manage.py migrate
python manage.py seed      # демо-дані
python manage.py runserver
```

## 🔗 Пов'язані уроки

| Урок | Тема |
|---|---|
| [django_drf1](../django_drf1/) | перші ендпоінти DRF (`@api_view`) |
| [django_drf3](../django_drf3/) | цей самий каталог, доведений до ладу |
| [django_drf5_serializers_validation](../django_drf5_serializers_validation/) | серіалізатори знімають ручну роботу |
| [ViewSets + Routers](../ViewSets%20%2B%20Routers/) | CRUD на автопілоті |
| [throttling example](../throttling%20example/) | обмеження кількості запитів |
