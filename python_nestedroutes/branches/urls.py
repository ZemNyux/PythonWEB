from django.urls import path
from . import views

urlpatterns = [
    path('', views.branches_list, name='branches_list'),
    path('london/', views.london, name='london'),
    path('paris/', views.paris, name='paris'),
]
