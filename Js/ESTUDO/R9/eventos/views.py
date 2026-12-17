from django.shortcuts import render, redirect
from django.views import generic
from .models import Evento
from .form import EventoModelForm, TicketFormSet
from django.urls import reverse_lazy, reverse
from django.utils import timezone
from django.db import transaction
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
# Create your views here.

class TicketFormSetMixin:
    
    def get_formset(self):
        if self.request.method == 'POST':
            return TicketFormSet(self.request.POST, instance=self.object)
        return TicketFormSet(instance=self.object)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["formset"] = self.get_formset()
        return context
    
    def form_valid(self, form):
        formset = self.get_formset()
        if not formset.is_valid():
            return self.form_invalid(form)
        with transaction.atomic():
            self.object = form.save()
            formset.instance = self.object
            formset.save()
        return redirect(self.get_success_url())    
    
class AuthorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.get_object().dono == self.request.user
    
class EventoListagemView(LoginRequiredMixin, generic.ListView):
    template_name = 'eventos/listagem_eventos.html'
    context_object_name = 'eventos'
    
    def get_queryset(self):
        return Evento.objects.filter(data__gte=timezone.localdate()).order_by('data')

class EventoCriarView(LoginRequiredMixin, TicketFormSetMixin, generic.CreateView):
    model = Evento
    form_class = EventoModelForm
    template_name = 'eventos/eventos.html'
    
    def get_success_url(self):
        return reverse('detalhes_eventos', kwargs={'pk':self.object.pk})
    
    def form_valid(self, form):
        form.instance.dono = self.request.user
        return super().form_valid(form)
    

class EventoDetalhesView(LoginRequiredMixin,generic.DetailView):
    model = Evento
    template_name = 'eventos/detalhes_eventos.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tickets'] = self.object.tickets.all()
        return context

class EventoEdicaoView(LoginRequiredMixin,AuthorRequiredMixin,TicketFormSetMixin, generic.UpdateView):
    model = Evento
    form_class = EventoModelForm
    template_name = 'eventos/eventos.html'
    success_url = reverse_lazy('listagem_eventos')
    

class EventoExcluirView(LoginRequiredMixin,AuthorRequiredMixin,generic.DeleteView):
    model = Evento
    template_name = 'eventos/excluir_eventos.html'
    success_url = reverse_lazy('listagem_eventos')