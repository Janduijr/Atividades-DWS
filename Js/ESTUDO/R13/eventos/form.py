from .models import Evento,Ticket
from django import forms
from django.forms import inlineformset_factory

class EventoModelForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = '__all__'
        widgets = {'data': forms.DateInput(attrs={'type':'date'})}
    
    def clean_titulo(self):
        titulo = self.cleaned_data.get('titulo', '')
        return titulo.strip()
    
TicketFormSet = inlineformset_factory(
    Evento,
    Ticket,
    fields = ['nome','preco'],
    extra = 1,
    min_num=1,
    validate_min=True,
    can_delete=True,
)
