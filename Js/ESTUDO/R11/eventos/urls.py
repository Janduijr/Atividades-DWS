from django.urls import path
from .views import ListaEvento, CriarEvento, DetalharEvento, AtualizarEvento, DeletarEvento

urlpatterns = [
    path('', ListaEvento.as_view(), name='lista'),
    path('criar/', CriarEvento.as_view(), name='criar'),
    path('<int:pk>/', DetalharEvento.as_view(), name='detalhes'),
    path('<int:pk>/atualizar/', AtualizarEvento.as_view(), name='atualizar'),
    path('<int:pk>/deletar/', DeletarEvento.as_view(), name='deletar')
]
