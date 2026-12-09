# PythonWEB

Навчальний репозиторій із прикладами Python, Django, Django REST Framework, Flask, ООП та MVC. Більшість папок є окремими проєктами; їхні залежності встановлюються незалежно.

## Вебпроєкти

| Технологія | Проєкт | Запуск |
|---|---|---|
| Django | [python_nestedroutes](python_nestedroutes) | `uv run --project python_nestedroutes python python_nestedroutes/manage.py runserver` |
| Django | [Django1](Django1), [Django2](Django2), [Django3](Django3) | `uv run --project <папка> python <папка>/manage.py runserver` |
| Django | [DjangoAsyncDef4](DjangoAsyncDef4), [DjangoCBV4](DjangoCBV4), [DjangoDiffFiles5](DjangoDiffFiles5), [DjangoEncapsulation6](DjangoEncapsulation6), [DjangoFirst](DjangoFirst) | `uv run --project <папка> python <папка>/manage.py runserver` |
| Django | [DjangoForms](DjangoForms), [DjangoMiddleWare10](DjangoMiddleWare10), [DjangoResponseClasses8](DjangoResponseClasses8), [DjangoTemperatureSensor7](DjangoTemperatureSensor7), [WetherForecastDjango3](WetherForecastDjango3) | `uv run --project <папка> python <папка>/manage.py runserver` |
| Django REST Framework | [django_drf1](DjangoRESTFramework/django_drf1), [django_drf2](DjangoRESTFramework/django_drf2), [django_drf3](DjangoRESTFramework/django_drf3) | `uv run --project <папка> python <папка>/manage.py runserver` |
| Django | [DjangoDBSQL](DjangoDBSQL/DjangoProject), [python_cortege](python_cortege-master/python_cortege-master) | Передавайте соответствующий вложенный путь в `--project` и к `manage.py` |
| Flask | [Flask1](Flask1) | `uv run --project Flask1 python Flask1/app.py` |
| Flask | [python_flask](python_flask), [pythonflask2](pythonflask2) | `uv run --project <папка> python <папка>/run.py` |

## Інші вправи

Папки [OOPPython1](OOPPython1), [OOPPython2](OOPPython2), [CommonExampleClassPython7](CommonExampleClassPython7), [FirstClassinPython6](FirstClassinPython6), [LamdaPython4](LamdaPython4), [MVCOOP](MVCOOP), [PythonProject](PythonProject), [PythonProject1](PythonProject1), [PythonTkinter](PythonTkinter) та [AnyTopicFilePY](AnyTopicFilePY) містять консольні, графічні або навчальні приклади. Деякі інші папки зберігають конспекти й фрагменти коду, а не самостійні застосунки.

## Встановлення та перевірка

Потрібні Python 3.15+ і [uv](https://docs.astral.sh/uv/). Для проєкту з `pyproject.toml` команди запускайте з кореня репозиторію, передаючи шлях у `--project`:

```bash
uv sync --project python_nestedroutes --locked
uv run --project python_nestedroutes python python_nestedroutes/manage.py check
uv run --project python_nestedroutes python python_nestedroutes/manage.py test
```

Для запуску будь-якого іншого Django-проєкту з кореня замініть шлях на його папку і вкажіть відповідний шлях до `manage.py`. Для Flask-проєктів використовуйте повний шлях до `run.py` або `app.py`. Папки з фрагментами коду не мають окремого середовища залежностей.
