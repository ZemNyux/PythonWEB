# 🚀 django_drf1 — перші кроки у Django REST Framework

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.x-092E20?logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django%20REST%20Framework-@api_view-A30000)
![Status](https://img.shields.io/badge/статус-✅%20перший%20ендпоінт-success)

## 🎓 Що це за урок

Перший дотик до DRF: мінімальний API без моделей і бази — два
GET-ендпоінти через декоратор **`@api_view`** та **`Response`**.

Поруч у проєкті живе й старенький шаблонний сайт Visual Studio
(`home` / `contact` / `about` на шаблонах) — щоб було наочно,
чим «класичний Django, що рендерить HTML» відрізняється від
«Django як бекенд, що повертає JSON».

## 🔌 Ендпоінти

| Метод | Шлях | Що повертає |
|---|---|---|
| GET | `/api/hello/` | привітання, статус та поточний час |
| GET | `/api/info/` | ехо запиту: path, method, query_params, headers, user |

```python
@api_view(['GET']) # декоратор: цей метод обробляє GET-запити
def hello_world(request):
    return Response({
        "message": "Привіт від Django REST Framework!",
        "status": "success",
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
```

## 🧠 Головне з уроку

- **`@api_view(['GET'])`** — декоратор, що перетворює звичайну функцію
  у DRF-ендпоінт (без нього `Response` не працює як треба).
- **`Response`** — повертає JSON; усередині можна віддавати звичайний `dict`.
- з об'єкта `request` доступні `request.path`, `request.method`,
  `request.query_params`, `request.headers` — API «дзеркало» для інспекції запиту.
- моделей і серіалізаторів тут ще немає — це чиста знайомство з механікою.

## 📚 Корисні посилання

- [Django REST Framework](https://www.django-rest-framework.org/)
- [REST API design tutorial](https://restfulapi.net/rest-api-design-tutorial-with-example/)
- [Конспект-gist](https://gist.github.com/sunmeat/210d3a4d99eedcfdcea12f443554dead)
- [encode/django-rest-framework](https://github.com/encode/django-rest-framework)
- [FastAPI](https://fastapi.tiangolo.com/) та [fastapi/fastapi](https://github.com/fastapi/fastapi)
- [Бенчмарк python-фреймворків для API](https://github.com/tanrax/python-api-frameworks-benchmark)
- [Розмова ChatGPT по темі](https://chatgpt.com/share/6b1abef8-a294-83eb-aa0a-989fd544197a)

> REST у курсі розглядається у чотирьох варіантах:
> **1)** vanilla django **2)** DRF **3)** FastAPI **4)** django ninja

## 🔗 Пов'язані уроки

| Урок | Тема |
|---|---|
| [django_drf2](../django_drf2/) | перший повноцінний REST API (function-based views) |
| [django_drf3](../django_drf3/) | доведений до ладу browsable API + seed з Deezer |
| [django_drf5_serializers_validation](../django_drf5_serializers_validation/) | серіалізатори та валідація |
| [ViewSets + Routers](../ViewSets%20%2B%20Routers/) | CRUD на автопілоті |
| [throttling example](../throttling%20example/) | обмеження кількості запитів |
