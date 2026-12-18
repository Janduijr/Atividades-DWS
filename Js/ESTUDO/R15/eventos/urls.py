from django.urls import path
from .views import ListarEventos, CriarEventos, DetalhesEventos, AtualizarEvento, DeletarEvento


urlpatterns = [
    path('', ListarEventos.as_view(), name='listar'),
    path('novo/', CriarEventos.as_view(), name='criar'),
    path('<int:pk>/', DetalhesEventos.as_view(), name='detalhes'),
    path('<int:pk>/atualizar/', AtualizarEvento.as_view(), name='atualizar'),
    path('<int:pk>/deletar/', DeletarEvento.as_view(), name='deletar')
]
