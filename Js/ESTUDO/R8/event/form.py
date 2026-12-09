from .models import Event
from django import forms


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title','date','capatiy','is_online', 'link', 'banner']
        widget = {'date': forms.DateInput(attrs={'type':'date'})}

    
    def clean_title(self):
        title = self.cleaned_data.get('title', '')
        return title.strip()