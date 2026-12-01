from django.urls import path
from .views import *

urlpatterns = [
    path('', autenticacion, name='autenticacion'),
    path('inicio/', inicio, name='inicio'),
    path('logout/', cerrar_sesion, name='logout'),
]