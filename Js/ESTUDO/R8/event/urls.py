from .views import ListarEventosView
from django.urls import path

urlpatterns = [
    path('', ListarEventosView.as_view(), name='listar_eventos'),
]
