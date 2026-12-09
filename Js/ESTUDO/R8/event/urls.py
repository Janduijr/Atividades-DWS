from .views import ListarEventosView, DetalhesEventosView, CriarEventosView, EditarEventosView, DeletarEventosView
from django.urls import path

urlpatterns = [
    path('', ListarEventosView.as_view(), name='listar_eventos'),
    path('<int:pk>/', DetalhesEventosView.as_view(), name='detalhes_eventos'),
    path('criar/', CriarEventosView.as_view(), name='criar_evento'),
    path('<int:pk>/editar/', EditarEventosView.as_view(), name='editar_evento'),
    path('<int:pk>/deletar/', DeletarEventosView.as_view(), name='deletar_evento'),
]
