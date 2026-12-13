from django.shortcuts import render
from django.views import generic
from .models import Evento
from django.urls import reverse_lazy, reverse
from .form import EventoModelForm
from django.utils import timezone
from .mixin import TicketFormSetMixin
# Create your views here.


class ListaEvento(generic.ListView):
    template_name = 'eventos/listagem.html'
    context_object_name = 'eventos'
    
    def get_queryset(self):
        return Evento.objects.filter(data__gte=timezone.localdate()).order_by('data')

class CriarEvento(TicketFormSetMixin,generic.CreateView):
    model = Evento
    form_class = EventoModelForm
    template_name = 'eventos/criar.html'
    
    def get_success_url(self):
        return reverse('detalhes', kwargs={'pk':self.get_object.pk})

class DetalharEvento(generic.DetailView):
    model = Evento
    template_name = 'eventos/detalhes.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tickets'] = self.object.tickets.all()
        return context
    
class AtualizarEvento(TicketFormSetMixin,generic.UpdateView):
    model = Evento
    form_class = EventoModelForm
    template_name = 'eventos/criar.html'
    success_url = reverse_lazy('lista')

class DeletarEvento(generic.DeleteView):
    model = Evento
    template_name = 'eventos/deletar.html'
    success_url = reverse_lazy('lista')
