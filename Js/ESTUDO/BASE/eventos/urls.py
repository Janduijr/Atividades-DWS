from django.urls import path
from .views import ListarEventos, CriarEventos, DetalharEvento, AtualizarEvento, DeletarEvento

urlpatterns = [
    path('', ListarEventos.as_view(), name='listar'),
    path('criar/', CriarEventos.as_view(), name='criar'),
    path('<int:pk>/', DetalharEvento.as_view(), name='detalhes'),
    path('<int:pk>/atualizar/', AtualizarEvento.as_view(), name='atualizar'),
    path('<int:pk>/deletar/', DeletarEvento.as_view(), name='deletar')
]
