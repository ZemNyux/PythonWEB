# ✦ SWAPI — Galactic Analytics

Навчальний Django + Django REST Framework проєкт українською. Шість каталогів SWAPI, 20 автоматичних рейтингів, діаграми, калькулятор гравітації, адаптивний космічний дизайн та окремий журнал спостережень.

## Запуск у PyCharm (Windows)

1. Відкрити репозиторій у PyCharm (Get from VCS).
2. Обрати Python 3.12 і створити virtualenv.
3. У терміналі проєкту виконати:

```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py import_swapi
python manage.py runserver
```

Сайт: http://127.0.0.1:8000/ — DRF: http://127.0.0.1:8000/api/

Для адміністратора: `python manage.py createsuperuser`. Для тестів: `python manage.py test`.

## Архітектура

- config — settings, URL, WSGI/ASGI.
- galaxy/models.py — 6 окремих моделей, ORM, FK та M2M, Observation.
- serializers.py — ModelSerializer та аналітичний Serializer.
- views.py — TemplateView, ReadOnlyModelViewSet, AnalyticsViewSet.
- urls.py — DefaultRouter.
- analytics.py — чисті функції перетворення значень та агрегації.
- management/commands/import_swapi.py — HTTPS, пагінація, повторні спроби, транзакція та повторний імпорт без дублікатів.
- templates / static — Django Templates, CSS, JS; Chart.js із резервним текстовим графіком.
- migrations, tests, GitHub Actions.

## API

`/api/characters/`, `/api/planets/`, `/api/films/`, `/api/starships/`, `/api/vehicles/`, `/api/species/`, `/api/analytics/`, `/api/analytics/height/`, `/api/analytics/gravity/`, `/api/observations/`, `/api/stats/`.

Каталоги підтримують `?search=Luke`. Журнал підтримує `?status=observed` або `?action=roar`. API лише для читання; редагування через admin.

## 20 рейтингів

1–5: зріст, маса, рік народження BBY/ABY, фільми, різні транспортні засоби пілота.
6–12: щільність населення, діаметр, доба, рік, вода, гравітація, homeworld.
13–18: ціна, атмосферна швидкість, клас гіпердвигуна (менше — краще), довжина, пасажири, вантаж.
19–20: середня тривалість життя виду, мови за кількістю видів.

Відсутні/неоднозначні числові дані пропускаються, не перетворюються на нулі. Щільність — оцінка для сфери. BBY від'ємний, ABY додатний. Гравітаційний калькулятор використовує 9,80665 м/с² як земний стандарт. Підрахунки стосуються лише записів SWAPI. Режим Чубакки — посилання на upstream формат wookiee, доступність залежить від SWAPI. Журнал спостережень не має вигаданих чисел; ручні записи та demo розділені статусом. Дані завантажуються командою імпорту, база SQLite не комітиться. Без мережі сайт працює з уже імпортованою базою; Chart.js і шрифт необов'язкові.

Джерело: https://swapi.dev/documentation. Неофіційний фанатський навчальний проєкт. Не призначений для production без налаштування секретного ключа, DEBUG, HTTPS і дозволених хостів.

## Деплой на Vercel

Див. [покрокову інструкцію](DEPLOY_VERCEL.md). Підтримуються PostgreSQL через DATABASE_URL / POSTGRES_URL та SQLite для локальної розробки. Перед першим деплоєм перевір наявну схему БД; автоматичні міграції та імпорт під час збірки вимкнені.
