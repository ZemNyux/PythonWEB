# 🎧 django_drf3 — browsable API, доведений до ладу

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.x-092E20?logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django%20REST%20Framework-browsable%20API-A30000)
![Status](https://img.shields.io/badge/статус-✅%20seed%20з%20Deezer-success)

## 🎓 Що це за урок

Той самий музичний каталог (Artist / Album / Track / Genre), що й у
[drf2](../django_drf2/), але приведений до робочого стану:
охайні мігації, сид-команда з демо-даними, запуск через **uv**
та browsable API, який DRF віддає з коробки.

Цей проєкт — «еталонна база» курсу: від нього росте
[drf5 (серіалізатори)](../django_drf5_serializers_validation/)
та [ViewSets + Routers](../ViewSets%20%2B%20Routers/).

## 🚀 Запуск

```powershell
uv sync --locked --project DjangoRESTFramework/django_drf3
uv run --locked --project DjangoRESTFramework/django_drf3 python DjangoRESTFramework/django_drf3/manage.py check
uv run --locked --project DjangoRESTFramework/django_drf3 python DjangoRESTFramework/django_drf3/manage.py migrate
uv run --locked --project DjangoRESTFramework/django_drf3 python DjangoRESTFramework/django_drf3/manage.py runserver
```

Схему БД створють зачекіні мігації — **`migrate` перед першим відкриттям API обов'язковий**.

## 🌱 Сід-команда

```bash
python manage.py seed
```

Опційна команда `seed` тягне демо-дані виконавців/альбомів/треків
з **Deezer** і вимагає доступу до інтернету.
Файл `db.sqlite3` у репо не комітиться — база народжується з мігацій + сіду.

## 🧠 Головне з уроку

- browsable API: відкрив ендпоінт у браузері — отримав і JSON,
  і HTML-інтерфейс DRF для тестування запитів.
- той самий function-based стиль, що й у drf2: усе руками,
  `get_object_or_404`, `select_related` / `prefetch_related`.
- `.gitignore` / `.gitattributes` — проєкт приведений до
  гігієнічного стану (без sqlite і media в репозиторії).

## 🔌 Ендпоінти

Ідентичні [drf2](../django_drf2/) — див. таблицю там:
`artists`, `albums`, `tracks`, `genres` плюс вкладені
`albums/`, `tracks/` від кожного батька.

## 🔗 Пов'язані уроки

| Урок | Тема |
|---|---|
| [django_drf1](../django_drf1/) | перші ендпоінти DRF (`@api_view`) |
| [django_drf2](../django_drf2/) | перший повноцінний REST API |
| [django_drf5_serializers_validation](../django_drf5_serializers_validation/) | серіалізатори та валідація (на основі цього проєкту) |
| [ViewSets + Routers](../ViewSets%20%2B%20Routers/) | CRUD на автопілоті |
| [throttling example](../throttling%20example/) | обмеження кількості запитів |
