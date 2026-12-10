"""Derived metrics. Unknown, n/a and non-numeric values never become zero."""
import math
import re
from collections import Counter
from django.db.models import Count
from .models import Character, Planet, Starship, Species

EARTH_DIAMETER = 12742

def number(value):
    try:
        value = float(str(value).replace(",", "").strip())
        return value if math.isfinite(value) and value >= 0 else None
    except (ValueError, TypeError):
        return None

def birth(value):
    match = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*(BBY|ABY)\s*", str(value), re.I)
    if not match:
        return None
    amount = float(match.group(1))
    return -amount if match.group(2).upper() == "BBY" else amount

def gravity(value):
    match = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*(?:standard|g)?\s*", str(value), re.I)
    return number(match.group(1)) if match else None

def density(planet):
    d, p = number(planet.diameter), number(planet.population)
    return p / (math.pi * d * d) if d and p is not None else None

def ranking(items, metric, ascending=False, positive=False):
    result = []
    for item in items:
        value = metric(item)
        if value is None or (positive and value <= 0):
            continue
        result.append({"name": str(item), "value": round(value, 6), "source_url": item.source_url})
    result.sort(key=lambda row: (row["value"] if ascending else -row["value"], row["name"]))
    return result

def analytics():
    people = list(Character.objects.annotate(film_total=Count("films", distinct=True),
        ship_total=Count("starships", distinct=True), vehicle_total=Count("vehicles", distinct=True)))
    planets = list(Planet.objects.annotate(resident_total=Count("residents", distinct=True)))
    ships, species = list(Starship.objects.all()), list(Species.objects.all())
    cards = []
    def add(key, group, title, detail, unit, rows, low=False, extra=None):
        top = rows[:5]
        maximum = max((abs(r["value"]) for r in top), default=0)
        for row in top:
            row["bar"] = round(abs(row["value"]) / maximum * 100, 2) if maximum else 0
        cards.append(dict(key=key, group=group, title=title, detail=detail, unit=unit,
            rows=top, known_count=len(rows), leader=top[0] if top else None,
            lowest=min(rows, key=lambda r: r["value"]) if low and rows else None,
            extra=extra))
    def numeric(key, group, title, detail, unit, items, field, low=False, positive=False, ascending=False):
        add(key, group, title, detail, unit,
            ranking(items, lambda o: number(getattr(o, field)), ascending, positive), low)
    c,p,s,b = "Персонажі", "Планети", "Кораблі", "Цивілізації"
    numeric("height",c,"Гіганти та карлики","Зріст персонажів; найвищий і найнижчий.","см",people,"height",True,True)
    numeric("mass",c,"Галактичні важковаговики","Найбільша відома маса персонажа.","кг",people,"mass",False,True)
    add("birth",c,"Найдавніші персонажі","Рік народження відносно битви при Явіні; від'ємний = BBY. Не вік.","BBY/ABY",ranking(people,lambda o:birth(o.birth_year),True))
    add("films",c,"Зірки кіносаги","Кількість пов'язаних фільмів у SWAPI.","фільмів",ranking(people,lambda o:o.film_total))
    add("pilots",c,"Універсальні пілоти","Різні кораблі й наземні транспортні засоби, а не кількість польотів.","од.",ranking(people,lambda o:o.ship_total+o.vehicle_total))
    add("density",p,"Галактичні мегаполіси","Оцінка населення / площа сфери (π × діаметр²).","осіб/км²",ranking(planets,density))
    add("diameter",p,"Планети-гіганти","Діаметр світів порівняно із Землею (12 742 км).","км",ranking(planets,lambda o:number(o.diameter),positive=True),extra="Земля: 12 742 км")
    numeric("day",p,"Де день триває вічність","Найдовша й найкоротша доба.","год",planets,"rotation_period",True,True)
    numeric("year",p,"Новий рік щотижня","Найдовший та найкоротший орбітальний період.","діб",planets,"orbital_period",True,True)
    add("water",p,"Водні світи","Частка поверхні під водою, від 0 до 100%.","%",ranking(planets,lambda o: v if (v:=number(o.surface_water)) is not None and v<=100 else None))
    add("gravity",p,"Гравітаційне пекло","Тільки однозначні числові значення стандартної гравітації.","g",ranking(planets,lambda o:gravity(o.gravity)))
    add("homeworld",p,"Батьківщина легенд","Кількість персонажів із цим homeworld; це також може бути місце проживання.","перс.",ranking([o for o in planets if o.name.lower()!="unknown"],lambda o:o.resident_total))
    numeric("price",s,"Найдорожчі іграшки","Відома ціна кораблів.","кредитів",ships,"cost_in_credits")
    numeric("speed",s,"Космічні перегони","Максимальна швидкість в атмосфері, не швидкість у вакуумі.","км/год",ships,"max_atmosphering_speed",False,True)
    numeric("hyperdrive",s,"Майстри гіперпростору","Клас гіпердвигуна: менше число означає кращий клас.","клас",ships,"hyperdrive_rating",False,True,True)
    numeric("length",s,"Летючі міста","Довжина кораблів.","м",ships,"length",False,True)
    numeric("passengers",s,"Космічні маршрутки","Максимальна кількість пасажирів.","пас.",ships,"passengers")
    numeric("cargo",s,"Галактичні далекобійники","Відома вантажопідйомність.","кг",ships,"cargo_capacity")
    numeric("lifespan",b,"Майже безсмертні","Середня тривалість життя виду; не вік окремої істоти.","років",species,"average_lifespan",False,True)
    languages = Counter(o.language.strip() for o in species if o.language.strip().lower() not in ("unknown","n/a","none",""))
    rows = [{"name":k,"value":v,"source_url":"https://swapi.dev/api/species/"} for k,v in sorted(languages.items(),key=lambda x:(-x[1],x[0]))]
    add("languages",b,"Галактичний Вавилон","Кількість видів за вказаною мовою; не кількість носіїв.","видів",rows)
    return cards

def gravity_worlds():
    return [{"name":p.name,"g":g} for p in Planet.objects.all()
            if (g:=gravity(p.gravity)) is not None and p.name.lower()!="unknown"]
