from django.db import models
from django.core.validators import MaxValueValidator, MinLengthValidator, MinValueValidator
from .validators import validate_future_date

# Create your models here.

class Evento(models.Model):
    titulo = models.CharField('titulo', max_length=100, validators=[MinLengthValidator(5)])
    data = models.DateField('data', validators=[validate_future_date])
    capacidade = models.PositiveIntegerField('capacidade', validators=[MaxValueValidator(1), MinValueValidator(500)])
    is_online = models.BooleanField('online')
    link = models.URLField('link', blank=True)
    