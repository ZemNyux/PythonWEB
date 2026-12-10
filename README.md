<div align="center">

# 🌐 ZemNyux Inc. — Корпоративний веб-портал та Дашборд

**Повноцінний full-stack проєкт на Django 6.1, Django REST Framework та React (Vite), розгорнутий у продакшені на Vercel.**

[![Python](https://img.shields.io/badge/Python-3.14+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-6.1-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![DRF](https://img.shields.io/badge/Django_REST-API-ff1709?style=for-the-badge&logo=django&logoColor=white)](https://www.django-rest-framework.org/)
[![React](https://img.shields.io/badge/React-Vite-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev/)
[![PostgreSQL](https://img.shields.io/badge/Neon-PostgreSQL-336791?style=for-the-badge&logo=postgresql&logoColor=white)](https://neon.tech/)
[![Vercel](https://img.shields.io/badge/Deployed_on-Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://vercel.com/)

[🚀 Веб-портал](https://python-web-master.vercel.app/) · [📊 React-дашборд](https://python-web-dashboard.vercel.app/) · [⚡ REST API](https://python-web-master.vercel.app/api/) · [🛡️ Адмін-панель](https://python-web-master.vercel.app/admin/)

</div>

---

## 🔗 Живі посилання (Production)

| Компонент | URL | Опис |
| :--- | :--- | :--- |
| **Корпоративний портал** | [python-web-master.vercel.app](https://python-web-master.vercel.app/) | Основний Django-сайт із вкладеними маршрутами та авторизацією |
| **React-дашборд** | [python-web-dashboard.vercel.app](https://python-web-dashboard.vercel.app/) | Окремий SPA-клієнт на React + Vite для перегляду даних компанії |
| **REST API (DRF)** | [python-web-master.vercel.app/api/](https://python-web-master.vercel.app/api/) | Browsable API та JSON-колекції (`?format=json`) |
| **Агрегований API** | [python-web-master.vercel.app/api/company/](https://python-web-master.vercel.app/api/company/) | Ендпоїнт, з якого отримує дані React-дашборд |
| **Control Room (Admin)** | [python-web-master.vercel.app/admin/](https://python-web-master.vercel.app/admin/) | Кастомна адмін-панель ZemNyux у темній бірюзовій палітрі |

---

## 🏗️ Архітектура проєкту

```text
┌─────────────────────────────┐         GET /api/company/         ┌─────────────────────────────┐
│   React + Vite Dashboard    │ ────────────────────────────────► │    Django 6.1 + DRF API     │
│  (python-web-dashboard)     │ ◄──────────────────────────────── │    (python-web-master)      │
└─────────────────────────────┘               JSON                └──────────────┬──────────────┘
                                                                                 │
                                                     ┌───────────────────────────┴───────────────────────────┐
                                                     ▼                                                       ▼
                                       ┌──────────────────────────┐                            ┌──────────────────────────┐
                                       │     Neon PostgreSQL      │                            │       Vercel Blob        │
                                       │  (Production Database)   │                            │     (Media Storage)      │
                                       └──────────────────────────┘                            └──────────────────────────┘
```

- **Локально:** SQLite (`db.sqlite3`) + локальна папка `media/`.
- **У продакшені (Vercel):** Neon PostgreSQL + Vercel Blob Storage + автоматичні міграції під час збірки через `build.py`.

---

## ✨ Основні можливості

### 🧭 Маршрутизація та архітектура URL
- **Основні розділи:** Головна (`/`), Про компанію (`/about/`), Керівництво (`/management/`), Новини (`/news/`), Філії (`/branches/`), Контакти (`/contacts/`).
- **Вкладені маршрути (`nested routes`) та динамічні параметри:**
  - `/branches/london|paris|berlin/` — деталі філій (єдиний generic view).
  - `/branches/London/` → **302 Redirect** на lowercase-канон.
  - `/branches/history/`, `/branches/history/dates/`, `/branches/history/facts/`.
  - `/contacts/<slug:country>/` — представництва (`ukraine`, `france`, `austria`, `germany`).
- **Переадресації (Redirects):** `/branch/` → `/branches/`, `/contact/` → `/contacts/`, `/history/` → `/branches/history/`, а також канонізація шляхів `/news/...`, `/about/...`, `/management/...`.
- **Кастомна сторінка 404** у фірмовому стилі порталу.

### 🗄️ Моделі, База даних та Кастомна адмінка
Контент наповнюється автоматично через seed-міграції (`company.0002_seed_demo_data` та міграції `core` / `branches`).

**Додаток `company` («Моя компанія»):**

| Модель | Призначення | Основні поля |
| :--- | :--- | :--- |
| `Department` | Відділ | `name`, `code`, `description`, `head_name`, `is_active` |
| `Employee` | Працівник | `full_name`, `position`, `email`, `phone`, `department` |
| `Project` | Проєкт | `title`, `code`, `status`, `budget`, `start_date`, `image` |
| `Client` | Клієнт | `name`, `industry`, `contact_email`, `country`, `is_active` |
| `Contract` | Договір | `number`, `title`, `amount`, `signed_on`, `client` |

- **ZemNyux Control Room (`/admin/`):** кастомізована адмін-панель у темній бірюзовій палітрі зі швидкими переходами до реєстрів, пошуком, фільтрами та завантаженням зображень проєктів.
- **Аутентифікація:** `/accounts/register/`, `/accounts/login/`, `/accounts/logout/` на базі `auth_user` із хешуванням паролів та сесіями в БД (головна сторінка `/` доступна авторизованим користувачам).

### ⚙️ Middleware, Шаблони та UI
- **Кастомні Middleware:**
  1. `log_requests` — логування HTTP-методу, URL, статусу відповіді та часу виконання.
  2. `CustomHeaderMiddleware` — додавання заголовків `X-Powered-By` та `X-Company-Name`.
- **Шаблони та фільтри:**
  - Власні сутності у `core/entities.py` (`MetricCard`, `ServiceOffer`, `LeaderProfile`).
  - Наслідування від `base.html`, теги `{% with %}`, `{% if %}`, `{% for %}`, стандартні фільтри (`length`, `date`, `truncatewords`, `upper`, `default`).
  - Кастомні фільтри у `core/templatetags/company_extras.py`: `format_phone`, `status_badge`.
- **Дизайн:** типографіка **Manrope** + **Source Serif 4**, палітра *ink / teal*, sticky navbar, breadcrumbs, timeline та інтерактивна форма звернень.

---

## ⚡ REST API («Моя Компанія»)

Усі колекції доступні через Django REST Framework (Browsable API або чистий JSON через `?format=json`):

| Колекція | Список (GET) | Деталі запису (GET) |
| :--- | :--- | :--- |
| **Відділи** | `/api/departments/` | `/api/departments/<id>/` |
| **Працівники** | `/api/employees/` | `/api/employees/<id>/` |
| **Проєкти** | `/api/projects/` | `/api/projects/<id>/` |
| **Клієнти** | `/api/clients/` | `/api/clients/<id>/` |
| **Договори** | `/api/contracts/` | `/api/contracts/<id>/` |
| **Усі дані (для React)** | `/api/company/` | — |

> *Примітка:* API працює в режимі читання (`read-only`); створення та редагування записів виконується через захищену адмін-панель `/admin/`.

---

## 🚀 Швидкий старт (Локальна розробка)

### 1. Запуск Django-бэкенду

```bash
# Клонування репозиторію та підготовка .env
cp .env.example .env

# Встановлення залежностей (через uv)
uv sync

# Застосування міграцій (автоматично створює демо-дані)
uv run python manage.py migrate

# (Опціонально) Створення адміністратора
uv run python manage.py createsuperuser

# Запуск сервера розробки
uv run python manage.py runserver
```

### 2. Запуск React-дашборду

У другому вікні термінала:

```bash
cd react-client
npm install
npm run dev
```

Відкрийте у браузері `http://localhost:5173` (переконайтеся, що Django-сервер запущений на `http://127.0.0.1:8000`).

---

## 🔐 Змінні середовища (`.env`)

| Змінна | Призначення | Приклад / Значення |
| :--- | :--- | :--- |
| `DJANGO_SECRET_KEY` | Секретний ключ Django (обов'язково змінити у prod) | `django-insecure-...` |
| `DJANGO_DEBUG` | Режим налагодження (`1` — локально, `0` — prod) | `1` / `0` |
| `DJANGO_ALLOWED_HOSTS` | Дозволені хости через кому | `localhost,127.0.0.1` |
| `DATABASE_URL` | Підключення до Neon PostgreSQL *(Production)* | `postgresql://...` |
| `BLOB_READ_WRITE_TOKEN` | Токен Vercel Blob для медіафайлів *(Production)* | `vercel_blob_rw_...` |
| `VITE_API_URL` | URL API бэкенду для React-клієнта *(у `react-client/`)* | `https://python-web-master.vercel.app/api/company/` |

---

## 📁 Структура проєкту

```text
PythonWEB-master/
├── company_site/        # Налаштування Django, кореневий urls.py, WSGI/ASGI
├── core/                # Основні сторінки, entities.py, кастомні templatetags
├── branches/            # Додаток філій, історія, факти
├── company/             # Додаток «Моя компанія» (моделі, DRF API, seed-міграції)
├── middleware/          # Кастомні middleware (логування та заголовки)
├── templates/           # HTML-шаблони порталу та кастомної адмінки (admin/)
├── static/              # CSS-стилі (style.css, admin.css)
├── react-client/        # Окремий React + Vite дашборд
├── build.py             # Скрипт автоматичних міграцій для Vercel
├── pyproject.toml       # Конфігурація залежностей та білду
└── DEPLOY_VERCEL.md     # Детальна інструкція з деплою на Vercel
```

---

## ☁️ Деплой на Vercel

Покрокова інструкція з налаштування Neon PostgreSQL, Vercel Blob, змінних середовища та окремого деплою React-клієнта знаходиться у файлі [`DEPLOY_VERCEL.md`](DEPLOY_VERCEL.md).
