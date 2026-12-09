from django.shortcuts import render, redirect
from django.urls import reverse_lazy, reverse
from .models import Event
from django.views import generic
from .form import EventForm, TicketFormSet
from django.utils import timezone
from django.db import transaction
# Create your views here.

class TicketFormSetMixin:
    def get_success_url(self):
            return reverse('detalhes_eventos', kwargs={'pk': self.object.pk})
    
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
    

class ListarEventosView(generic.ListView):
    template_name = 'event/listar_eventos.html'
    context_object_name = 'eventos'
    
    def get_queryset(self):
        return Event.objects.filter(date__gte=timezone.localdate()).order_by('date')
    

class DetalhesEventosView(generic.DetailView):
    model = Event
    template_name = 'event/detalhes_eventos.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["tickets"] = self.object.tickets.all()
        return context
    
class CriarEventosView(TicketFormSetMixin, generic.CreateView):
    model = Event
    form_class = EventForm
    template_name = 'event/criar_evento.html'
    
    
    
class EditarEventosView(TicketFormSetMixin, generic.UpdateView):
    model = Event
    form_class = EventForm
    template_name = 'event/editar_evento.html'
    success_url = reverse_lazy('listar_eventos')

class DeletarEventosView(generic.DeleteView):
    model = Event
    template_name = 'event/deletar_evento.html'
    success_url = reverse_lazy('listar_eventos')
    

