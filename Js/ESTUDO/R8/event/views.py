from django.shortcuts import render
from .models import Event
# Create your views here.

def Listar_eventos(request):
    eventos = Event.objects.all()
    context = {
        'eventos':eventos
    }
    return render(request, 'event/listar_eventos.html', context)