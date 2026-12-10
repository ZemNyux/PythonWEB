# Деплой SWAPI на Vercel

Проєкт використовує нативну підтримку Django у Vercel (Python 3.12, WSGI). Vercel виявляє manage.py та config.wsgi.application і збирає статичні файли для CDN. Локальний запуск у PyCharm з SQLite залишається доступним.

## 1. Підключення наявної бази

1. Відкрий https://vercel.com/dashboard. Якщо проєкт ще не існує, імпортуй https://github.com/sunmeat/swapi через https://vercel.com/new.
2. Framework Preset: Django, Root Directory: корінь репозиторію, Production Branch: main. Не встановлюй власні Install/Build/Output overrides.
3. У Storage вибери наявну PostgreSQL (Star Wars), Connect Project, вибери потрібний проєкт. Не створюй нову базу. Перевір, що у Settings → Environment Variables з'явився DATABASE_URL або POSTGRES_URL (звичайний PostgreSQL URL, не Prisma-specific URL).
4. Додай DJANGO_SECRET_KEY (унікальне випадкове значення). Згенеруй локально: `python -c "import secrets; print(secrets.token_urlsafe(64))"`.
5. Для власного домену за потреби додай DJANGO_ALLOWED_HOSTS (хости без https, через кому) та DJANGO_CSRF_TRUSTED_ORIGINS (https:// з доменом). Vercel deployment/branch/production URL дозволяються автоматично, якщо системні env доступні.
6. Production змінні застосовуй лише до Production; для Preview використовуй окрему тестову БД/гілку. Увімкни Automatically expose System Environment Variables, якщо вимкнено.

## 2. Перевірити схему перед першим деплоєм

Міграції НЕ запускаються автоматично під час збірки або HTTP-запиту: це захищає наявну БД від несподіваних змін і паралельних міграцій. Зроби резервну копію бази та переконайся, що вона належить цьому Django-проєкту (таблиці galaxy_* та django_migrations). Якщо це база іншого застосунку, перевір сумісність перед будь-якими змінами.

У локальному клоні (PowerShell, після встановлення Vercel CLI та авторизації):

```powershell
git clone https://github.com/sunmeat/swapi.git
cd swapi
python -m pip install -r requirements.txt
vercel link
vercel env pull .env.local --environment=production
python manage.py showmigrations
python manage.py migrate --plan
```

Перевір, що vercel link вказує на правильний проєкт. .env.local ігнорується Git; не публікуй його. Якщо провайдер видає окремий прямий URL (наприклад DATABASE_URL_UNPOOLED), для міграцій використовуй його як DATABASE_URL у поточному терміналі. Якщо змінні позначені Sensitive і не завантажуються CLI, отримай прямий URL у консолі провайдера та встанови його локально, не додаючи до Git.

Лише після перевірки плану та резервної копії виконай `python manage.py migrate` (якщо є незастосовані міграції). Якщо таблиці вже є, але Django не має історії міграцій, не використовуй --fake або --fake-initial без перевірки повної схеми.

Якщо каталоги вже заповнені, не запускай імпорт. Для порожньої сумісної БД можна виконати `python manage.py import_swapi` один раз; команда оновлює існуючі записи за SWAPI ID.

## 3. Деплой

Deploy / Redeploy у Vercel. Після зміни Environment Variables потрібен новий деплой. Перевір /, /api/, /api/characters/, /api/analytics/, /admin/ та /static/galaxy/style.css. У Build Logs перевір виявлення Django та collectstatic. У Runtime Logs перевір помилки PostgreSQL і Django.

Для локального режиму видали або перейменуй .env.local після завершення роботи з production; переконайся, що DATABASE_URL/POSTGRES_URL не встановлені в терміналі, перш ніж запускати тести. Не запускай тести проти production.

Документація: https://vercel.com/changelog/zero-configuration-django-support
