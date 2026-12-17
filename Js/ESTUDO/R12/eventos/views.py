from django.shortcuts import render, redirect
from django.urls import reverse_lazy, reverse
from django.views import generic
from .models import Evento
from .form import EventoModelForm
from django.utils import timezone
from .mixin import TicketFormSetMixin, UserTestMixin
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.



class ListarEventos(LoginRequiredMixin,generic.ListView):
    template_name = 'eventos/listar.html'
    context_object_name = 'eventos'
    
    def get_queryset(self):
        return Evento.objects.filter(data__gte=timezone.localdate()).order_by('data')

class CriarEventos(LoginRequiredMixin,TicketFormSetMixin, generic.CreateView):
    model = Evento
    form_class = EventoModelForm
    template_name = 'eventos/eventos.html'
    
    def get_success_url(self):
        return reverse('detalhes', kwargs={'pk':self.object.pk} )
    
    def form_valid(self, form):
        form.instance.dono = self.request.user
        return super().form_valid(form)
    
    

class DetalharEvento(LoginRequiredMixin,generic.DetailView):
    model = Evento
    template_name = 'eventos/detalhes.html'
    context_object_name = 'evento'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["tickets"] = self.object.tickets.all()
        return context
    

class AtualizarEvento(LoginRequiredMixin,UserTestMixin,TicketFormSetMixin,generic.UpdateView):
    model = Evento
    form_class = EventoModelForm
    template_name = 'eventos/eventos.html'
    success_url = reverse_lazy('listar')

class DeletarEvento(LoginRequiredMixin,UserTestMixin,generic.DeleteView):
    model = Evento
    template_name = 'eventos/deletar.html'
    success_url = reverse_lazy('listar')
    
    
    