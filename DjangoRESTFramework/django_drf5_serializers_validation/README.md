# 🧬 django_drf5 — Serializers + Validation

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.x-092E20?logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django%20REST%20Framework-serializers%20%2B%20validation-A30000)
![Status](https://img.shields.io/badge/статус-✅%20read%2Fwrite%20серіалізатори-success)

## 🎓 Що це за урок

Приклад побудовано на основі проєкту [sunmeat/django_drf3](https://github.com/sunmeat/django_drf3).

Порівняно з [drf3](../django_drf3/):
- ➕ додано `api/serializers.py`
- ✏️ змінено `api/views.py`

**Serializers** створюють правила перетворення JSON-об'єктів у Python-об'єкти
і навпаки — руками це робити в контролері більше не треба.
Заодно вони дають **валідацію** даних при створенні та оновленні.

## ⚖️ До і після

**Було (без серіалізаторів):**

```python
@api_view(['GET'])
def artist_list(request):
    artists = Artist.objects.all()
    data = [{
        'id': a.id, 'name': a.name, 'slug': a.slug,
        'country': a.country,
        'image': a.image.url if a.image else None,
    } for a in artists]
    return Response(data)
```

**Стало (з серіалізатором):**

```python
@api_view(['GET'])
def artist_list(request):
    artists = Artist.objects.all()
    serializer = ArtistSerializer(artists, many=True)
    return Response(serializer.data)
```

Обсяг коду суттєво зменшується: не треба вручну створювати
словник для кожного виконавця.

## 🧩 Серіалізатори в проєкті

| Серіалізатор | Призначення |
|---|---|
| `GenreSerializer` | простий приклад `ModelSerializer` |
| `ArtistSerializer` | + field-level валідація `validate_name()` |
| `AlbumReadSerializer` | важкий nested: artist і genres вкладені об'єкти |
| `AlbumWriteSerializer` | легкий ID-based + object-level валідація `validate()` |
| `TrackReadSerializer` | nested artists/album/genres + `SerializerMethodField` |
| `TrackWriteSerializer` | валідація `validate_duration()` і унікальності треку в альбомі |

### Навіщо READ і WRITE окремо?

> Два рівні API:
> - **READ** (важкий, nested, красивий JSON) — album підтягує треки й виконавця;
> - **WRITE** (легкий, ID-based) — POST/PUT приймає прості ID та мінімальні поля.
>
> Це дає контроль над API, кращу продуктивність і безпечну валідацію
> без перевантаження клієнта зайвими структурами.

## ✅ Як працює валідація

```python
serializer = ArtistSerializer(data=request.data)
if serializer.is_valid():   # !!!
    serializer.save()
    return Response(serializer.data, status=status.HTTP_201_CREATED)
return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
```

У момент `is_valid()` DRF запускає:

1. **Field-level validation** — `validate_<field>(self, value)` для кожного поля окремо
   (наприклад, ім'я коротше за 2 символи → `ValidationError`);
2. **Object-level validation** — `validate(self, attrs)` після field-level,
   працює з усіма даними разом (наприклад, «такий альбом уже існує
   для цього виконавця»);
3. якщо все ок — можна `save()`.

Ще в коді: **`partial=True`** у PUT/PATCH — дозволяє оновити лише
частину полів, не вимагаючи передавати все.

## 🔗 Пов'язані уроки

| Урок | Тема |
|---|---|
| [django_drf2](../django_drf2/) | усе руками — те, що серіалізатори автоматизують |
| [django_drf3](../django_drf3/) | база, на якій побудований цей приклад |
| [ViewSets + Routers](../ViewSets%20%2B%20Routers/) | ViewSet + read/write серіалізатори разом |
| [throttling example](../throttling%20example/) | обмеження кількості запитів |
