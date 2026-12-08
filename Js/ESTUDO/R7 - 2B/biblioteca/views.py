from django.shortcuts import render, redirect, get_object_or_404
from .models import Autor, Livro
from .form import LivroForm, FichaForm, AutorForm, LivroFormSet
from django.db import transaction
# Create your views here.

def Listar_livro(request):
    livros = Livro.objects.all()
    context = {
        'livros': livros
    }
    return render(request, 'biblioteca/listar_livros.html', context)

def Criar_livro(request):
    if request.method == 'POST':
        form_livro = LivroForm(request.POST, prefix='livro')
        form_ficha = FichaForm(request.POST, prefix='ficha')
        if form_ficha.is_valid() and form_livro.is_valid():
            with transaction.atomic():
                livro = form_livro.save()
                ficha = form_ficha.save(commit=False)
                ficha.livro = livro
                ficha.save()
            return redirect('listar_livro')
    
    else:
        form_livro = LivroForm(prefix='livro')
        form_ficha = FichaForm(prefix='ficha')
    
    context = {
        'form_livro': form_livro,
        'form_ficha' : form_ficha
    }
    return render(request, 'biblioteca/criar_livro.html', context)

def Criar_autor(request, pk=None):
    if pk:
        autor = get_object_or_404(Autor, pk=pk)
    else: 
        autor = None
    if request.method == 'POST':
        form = AutorForm(request.POST, instance=autor)
        formset = LivroFormSet(request.POST, instance=autor)
        if form.is_valid() and formset.is_valid():
            autor = form.save()
            formset.instance = autor
            formset.save()
            return redirect('listar_livro')
    else:
        form = AutorForm(instance=autor)
        formset = LivroFormSet(instance=autor)
    context = {
        'form':form,
        'formset':formset,
        'autor':autor
    }
    return render(request, 'biblioteca/criar_autor.html', context)
    
        