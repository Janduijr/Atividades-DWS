from django.shortcuts import render
from .models import Event
from django.views import generic
# Create your views here.

class ListarEventosView(generic.ListView):
    template_name = 'event/listar_eventos.html'
    context_object_name = 'eventos'
    
    def get_queryset(self):
        return Event.objects.all()