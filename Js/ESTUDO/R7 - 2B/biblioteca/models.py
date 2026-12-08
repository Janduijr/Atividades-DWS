from django.db import models

# Create your models here.
class Autor(models.Model):
    nome = models.CharField(max_length=100)
    
    class Meta:
        verbose_name = "Autor"
        verbose_name_plural = "Autores"
        ordering = ["nome"]
    
    def __str__(self):
        return self.nome

class Livro(models.Model):
    titulo = models.CharField(max_length=100)
    paginas = models.PositiveIntegerField()
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name='livros')
    
    class Meta:
        verbose_name = "Livro"
        verbose_name_plural = "Livros"
    
    def __str__(self):
        return self.titulo
    
class FichaTecnica(models.Model):
    livro = models.OneToOneField(Livro, on_delete=models.CASCADE, related_name='ficha')
    codigo = models.CharField(max_length=10)
    editora = models.CharField(max_length=100)