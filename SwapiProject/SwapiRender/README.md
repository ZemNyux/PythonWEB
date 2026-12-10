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

Джерело: https://swapi.dev/documentation. Неофіційний фанатський навчальний проєкт. Для публічного розгортання використовуйте налаштування Render нижче.

## Деплой на Render

### Автоматично (Blueprint)

1. Відкрити https://dashboard.render.com/ і підключити GitHub.
2. Обрати **New → Blueprint**, репозиторій `sunmeat/swapi_render`, гілку `main`.
3. Render прочитає `render.yaml`: вебсервіс Python та PostgreSQL у Frankfurt, обидва на плані Free.
4. Перевірити плани та натиснути Deploy / Apply. SECRET_KEY генерується автоматично, DATABASE_URL підключається з PostgreSQL.
5. Після деплою відкрити виданий Render URL. Перевірити `/`, `/api/`, `/api/characters/`, `/healthz/`.

### Вручну (якщо база вже існує)

Створіть Web Service, підключіть репозиторій, оберіть Python, main, Free та регіон вашої бази.

| Налаштування | Значення |
|---|---|
| Build Command | `bash build.sh` |
| Start Command | `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT --workers 1 --threads 2 --timeout 120 --access-logfile -` |
| Health Check Path | `/healthz/` |
| DEBUG | `False` |
| SECRET_KEY | Generate або надійний випадковий ключ |
| DATABASE_URL | Internal Database URL вашої PostgreSQL |

Python 3.12 задається у `.python-version`. Render-хост додається автоматично. Для власного домену додайте його до ALLOWED_HOSTS і HTTPS-адресу до CSRF_TRUSTED_ORIGINS (через кому).

Скрипт build.sh встановлює залежності, збирає статику CSS/JS/admin/DRF, запускає міграції та імпортує всі шість каталогів SWAPI, якщо хоча б один порожній. Якщо SWAPI недоступний, перша збірка зупиниться: повторіть Manual Deploy пізніше. Наступні деплої з наповненою базою не звертаються до SWAPI. Для ручного оновлення даних використовуйте `python manage.py import_swapi`.

Локальний запуск у PyCharm з SQLite збережено. За бажанням скопіюйте .env.example до .env. На Render потрібна PostgreSQL, бо файлова система Free непостійна. Для створення адміністратора без платного Shell додайте у Render Environment змінні DJANGO_SUPERUSER_USERNAME, DJANGO_SUPERUSER_PASSWORD (сильний унікальний пароль), необов'язково DJANGO_SUPERUSER_EMAIL, та виконайте Manual Deploy. Скрипт створить користувача лише якщо його ще немає; не перезаписує пароль. Після успішного створення видаліть змінну пароля з Render. Не комітьте секрети.

Free Web Service засинає після бездіяльності; безкоштовна PostgreSQL закінчує дію через 30 днів; лише одна безкоштовна база на workspace. Перевірте умови: https://render.com/docs/free. Для постійного зберігання виберіть відповідну довгострокову БД.

Документація: https://render.com/docs/deploy-django.
