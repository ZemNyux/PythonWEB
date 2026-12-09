# Django nested routes

Навчальний Django-проєкт, що показує підключення маршрутів окремого застосунку через `include()`.

## Маршрути

| URL | Сторінка |
|---|---|
| `/` | Головна |
| `/news/` | Новини |
| `/management/` | Керівництво |
| `/about/` | Про компанію |
| `/contacts/` | Контакти |
| `/branches/` | Список філій |
| `/branches/london/` | Філія в Лондоні |
| `/branches/paris/` | Філія в Парижі |

Головні URL проєкту передають маршрути до `core.urls`, а сторінки філій — до `branches.urls`. HTML-шаблони зберігаються у відповідних папках `templates`.

## Запуск з папки проєкту

```bash
uv sync --locked
uv run python manage.py check
uv run python manage.py test
uv run python manage.py runserver
```

## Запуск з кореня репозиторію

```bash
uv sync --project python_nestedroutes --locked
uv run --project python_nestedroutes python python_nestedroutes/manage.py check
uv run --project python_nestedroutes python python_nestedroutes/manage.py test
uv run --project python_nestedroutes python python_nestedroutes/manage.py runserver
```
