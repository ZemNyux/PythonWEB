# 🚦 throttling — обмеження кількості запитів (rate limit)

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![DRF](https://img.shields.io/badge/Django%20REST%20Framework-throttling-A30000)
![Status](https://img.shields.io/badge/статус-✅%20конспект%20settings.py-success)

## 🎓 Що це за урок

Міні-приклад: як у DRF обмежити кількість запитів до API.
Уся суть — в одному блоці `REST_FRAMEWORK` у `settings.py`,
тому ця папка — конспект налаштувань з живими коментарями.

## ⚙️ Ключові налаштування

```python
REST_FRAMEWORK = {
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',  # ліміт для анонімів
        'rest_framework.throttling.UserRateThrottle',  # ліміт для залогінених
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '10/day',
        'user': '10000/day',
    },
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication',
        'rest_framework.authentication.BasicAuthentication',
    ],
}

CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "unique-snowflake",
    }
}
```

| Налаштування | Що робить |
|---|---|
| `AnonRateThrottle` | ліміт для неавтентифікованих користувачів (за IP) |
| `UserRateThrottle` | ліміт для автентифікованих (за користувачем) |
| `DEFAULT_THROTTLE_RATES` | скільки запитів за період: `second` / `minute` / `hour` / `day` / `month` |
| `DEFAULT_AUTHENTICATION_CLASSES` | без цього DRF не знає, хто залогінений → user-ліміт не працює |
| `CACHES` (LocMemCache) | тут Django зберігає лічильники запитів |

## 💡 Підказки з коментарів у коді

> Обмеження діє лише для **прямих запитів до API**, а не для запитів
> через веб-інтерфейс: веб користується сесіями, а не токенами.
> Для ліміту на рівні веб-інтерфейсу писали б кастомний middleware.

> `LocMemCache` — вбудований кеш у пам'яті процесу, ідеально для
> розробки і тестів. У реальному застосунку — **Redis** або **Memcached**,
> а для великого трафіку спеціалізовані інструменти на кшталт
> **Cloudflare**, які надійно тримають ліміти без перевантаження сервера.

## 🧪 Як побачити в дії

Підніми будь-який з API-проєктів курсу ([drf2](../django_drf2/),
[drf3](../django_drf3/)) з цими налаштуваннями і дергай ендпоінт
більше за ліміт: на 11-й запит за день анонім отримає
**429 Too Many Requests**.

## 🔗 Пов'язані уроки

| Урок | Тема |
|---|---|
| [django_drf2](../django_drf2/) | function-based REST API |
| [django_drf3](../django_drf3/) | browsable API + seed з Deezer |
| [django_drf5_serializers_validation](../django_drf5_serializers_validation/) | серіалізатори та валідація |
| [ViewSets + Routers](../ViewSets%20%2B%20Routers/) | CRUD на автопілоті |
