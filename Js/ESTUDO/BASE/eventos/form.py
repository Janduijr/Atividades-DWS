from .models import Evento
from django import forms

class EventoModelForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = '__all__'
        #wigets
    
    #clean

