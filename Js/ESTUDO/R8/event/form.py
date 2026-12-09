from .models import Event, Ticket
from django import forms
from django.forms import inlineformset_factory


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title','date','capacity','is_online', 'link', 'banner']
        widgets = {'date': forms.DateInput(attrs={'type':'date'})}
    
    def clean_title(self):
        title = self.cleaned_data.get('title', '')
        return title.strip()

TicketFormSet = inlineformset_factory(
    Event,
    Ticket,
    fields = ['name', 'price'],
    extra= 1,
    min_num=1,
    validate_min=True,
    can_delete=True,
)