from .views import Listar_eventos
from django.urls import path

urlpatterns = [
    path('', Listar_eventos, name='listar_eventos'),
]
