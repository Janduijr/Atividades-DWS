from .models import Livro, FichaTecnica, Autor
from django import forms
from django.forms import inlineformset_factory

class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = '__all__'

class FichaForm(forms.ModelForm):
    class Meta:
        model = FichaTecnica
        fields = ["codigo", "editora"]

class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = '__all__'
        
LivroFormSet = inlineformset_factory(
    Autor,
    Livro,
    fields = ["titulo", 'paginas'],
    extra = 2
)