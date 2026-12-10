приклад побудовано на основі проєкту https://github.com/sunmeat/django_drf3

додано файл serializers.py

змінено файл views.py

------------------------------------------------------

serializer

@api_view(['GET'])
def artist_list(request):
    artists = Artist.objects.all()
    serializer = ArtistSerializer(artists, many=True) # завдяки серіалізатору можна перетворити список об'єктів Artist в список словників, які можуть бути легко перетворені в JSON
    return Response(serializer.data) # обсяг коду суттєво зменшується, бо не потрібно вручну створювати словник для кожного виконавця

 without serializers:
 
@api_view(['GET'])
def artist_list(request):
    """GET /api/artists/ - Список усіх виконавців"""
    artists = Artist.objects.all()
    data = [{
        'id': a.id,
        'name': a.name,
        'slug': a.slug,
        'country': a.country,
        'image': a.image.url if a.image else None,
    } for a in artists]
    return Response(data)

--------------------------------------------------------

PROBLEM:
 
є певна сутність БД
для неї треба зробити купу функцій контролера для КРУД операцій 

повернути всі об'єкти як результат
повернути один запис
змінити один запис
оновити один запис
видалити один запис
 


ViewSets + Routers

https://github.com/ZemNyux/PythonWEB/blob/main/DjangoRESTFramework/ViewSets%20%2B%20Routers/different%20files.py

Serializers - створюють правила перетворення джейсон об'єктів в пайтон об'єкти і навпаки (руками це робити в контролері більше не треба)

ViewSet - при спадкуванні дасть мінімум 5 методів для круд операцій, і їх не треба писати руками (було 5 функцій - став один клас на 4 рядки)

Routers - не треба прописувать і придумувать шляхи до енд-поінтів, вони сформуються автоматично на основі назви класа, було 56- рядків, став 1
