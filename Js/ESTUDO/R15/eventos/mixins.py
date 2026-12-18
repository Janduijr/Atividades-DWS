from .form import TicketFormSet
from django.db import transaction
from django.shortcuts import redirect
from django.contrib.auth.mixins import UserPassesTestMixin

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