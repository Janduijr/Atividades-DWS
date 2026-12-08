from django.urls import path
from .views import Listar_livro, Criar_livro, Criar_autor

urlpatterns = [
    path('', Listar_livro, name='listar_livro'),
    path('livro/criar/', Criar_livro, name='criar_livro'),
    path('autor/criar/', Criar_autor, name='criar_autor'),
    path('autor/editar/<int:pk>', Criar_autor, name='editar_autor'),
]
