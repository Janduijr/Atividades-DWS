from django.urls import path
from .views import EventoListagemView, EventoCriarView, EventoDetalhesView,EventoEdicaoView,EventoExcluirView
urlpatterns = [
    path('', EventoListagemView.as_view(), name='listagem_eventos'),
    path('criar/', EventoCriarView.as_view(), name='criar_eventos'),
    path('<int:pk>/', EventoDetalhesView.as_view(), name='detalhes_eventos'),
    path('<int:pk>/editar/', EventoEdicaoView.as_view(), name='edicao_eventos'),
    path('<int:pk>/excluir/', EventoExcluirView.as_view(), name='excluir_eventos')
]
