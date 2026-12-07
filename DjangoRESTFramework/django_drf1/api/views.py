from datetime import datetime
from django.shortcuts import render
from django.http import HttpRequest

###########################################################################################

from rest_framework.decorators import api_view
from rest_framework.response import Response
from datetime import datetime


@api_view(['GET']) # декоратор для вказівки, що цей метод обробляє GET запити
def hello_world(request):
    """Простий GET ендпоінт"""
    return Response({ # повертаємо JSON відповідь з повідомленням, статусом та часом
        "message": "Привіт від Django REST Framework!",
        "status": "success",
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })


@api_view(['GET'])
def get_info(request):
    """Другий GET - повертає інформацію про запит"""
    return Response({
        "path": request.path,
        "method": request.method,
        "query_params": dict(request.query_params),
        "headers": {
            "User-Agent": request.headers.get('User-Agent'),
            "Host": request.headers.get('Host'),
        },
        "user": str(request.user)
    })

###########################################################################################

def home(request):
    """Renders the home page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'api/index.html',
        {
            'title':'Home Page',
            'year':datetime.now().year,
        }
    )

def contact(request):
    """Renders the contact page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'api/contact.html',
        {
            'title':'Contact',
            'message':'Your contact page.',
            'year':datetime.now().year,
        }
    )

def about(request):
    """Renders the about page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'api/about.html',
        {
            'title':'About',
            'message':'Your application description page.',
            'year':datetime.now().year,
        }
    )