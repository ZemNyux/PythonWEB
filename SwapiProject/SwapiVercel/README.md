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

Джерело: https://swapi.dev/documentation. Неофіційний фанатський навчальний проєкт. Для публічного розгортання використовуйте налаштування Vercel нижче.

## Деплой на Vercel (Django + PostgreSQL)

Vercel підтримує Django нативно: визначає manage.py та WSGI_APPLICATION, запускає Python Function і збирає статику на CDN. Gunicorn, Docker, Render build.sh та перенаправлення на api/index.py не потрібні.

### Перший деплой

1. Відкрийте https://vercel.com/new та імпортуйте `sunmeat/swapi_vercel`. Framework Preset: Django (автовизначення), Root Directory: корінь, Production Branch: main.
2. До першого успішного деплою підключіть PostgreSQL: Vercel Marketplace / Storage → Neon → створити БД → підключити до цього проєкту. Оберіть безкоштовний план, якщо доступний. Якщо інтерфейс вимагає спочатку створити проєкт і перший деплой падає, підключіть БД та змінні в його Settings і повторіть Deploy.
3. Перевірте змінні середовища Production: DATABASE_URL (pooled) та DATABASE_URL_UNPOOLED (direct) мають бути заповнені інтеграцією Neon. Не використовуйте Internal Database URL з Render.
4. У Settings → Environment Variables додайте DJANGO_SECRET_KEY (випадковий надійний ключ) та DJANGO_DEBUG=False. Вкажіть Production. Системні VERCEL_URL і VERCEL_PROJECT_PRODUCTION_URL дозволяються автоматично. Не вимикайте автоматичне надання системних змінних.
5. Build Command вже визначений у vercel.json: python scripts/prepare_vercel.py. Install Command та Output Directory залиште за замовчуванням. Start Command відсутня.
6. За бажанням додайте DJANGO_SUPERUSER_USERNAME, DJANGO_SUPERUSER_EMAIL і DJANGO_SUPERUSER_PASSWORD (сильний пароль) тільки для Production. Після створення адміністратора видаліть змінну пароля та повторно розгорніть проєкт.
7. Натисніть Deploy, перевірте build logs і сторінки /, /api/, /api/characters/, /admin/ та /healthz/.

Vercel використовує Python 3.12 з .python-version. Скрипт підготовки виконує міграції, початковий імпорт шести каталогів SWAPI та опційне створення адміністратора. Статика збирається нативним Django builder Vercel. Імпорт не повторюється, якщо всі каталоги вже заповнені. Якщо SWAPI недоступний під час першого імпорту, збірка завершиться помилкою; повторіть деплой після відновлення SWAPI. Для ручного оновлення запустіть python manage.py import_swapi з доступом до потрібної БД.

### Preview та власні домени

За замовчуванням Preview не запускає міграції та імпорт, щоб не змінювати production БД. Для Preview використовуйте тільки окрему гілку Neon і окремі змінні (включно з ключем). Після перевірки, що URL належать ізольованій БД, задайте SWAPI_SETUP_PREVIEW_DB=1 лише для Preview. Не підключайте production URL до Preview.

Для власного домену задайте DJANGO_ALLOWED_HOSTS (імена через кому) і DJANGO_CSRF_TRUSTED_ORIGINS (HTTPS origins через кому). Локальний PyCharm із SQLite продовжує працювати без хмарних змінних; .env.example можна скопіювати в .env для локальної розробки. Не комітьте реальні секрети.

Документація: https://vercel.com/changelog/zero-configuration-django-support та https://vercel.com/templates/python/django-notes.
