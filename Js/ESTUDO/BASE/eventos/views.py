from django.shortcuts import render
from django.urls import reverse_lazy
from django.views import generic
from .models import Evento
from .form import EventoModelForm

# Create your views here.

class ListarEventos(generic.ListView):
    template_name = 'eventos/listar.html'
    context_object_name = 'eventos'
    
    def get_queryset(self):
        return Evento.objects.all()

class CriarEventos( generic.CreateView):
    model = Evento
    form_class = EventoModelForm
    template_name = 'eventos/eventos.html'
      


class DetalharEvento(generic.DetailView):
    model = Evento
    template_name = 'eventos/detalhes.html'
    context_object_name = 'evento'
    

class AtualizarEvento(generic.UpdateView):
    model = Evento
    form_class = EventoModelForm
    template_name = 'eventos/eventos.html'
    success_url = reverse_lazy('listar')

class DeletarEvento(generic.DeleteView):
    model = Evento
    template_name = 'eventos/deletar.html'
    success_url = reverse_lazy('listar')
    
    
    