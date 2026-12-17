from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator,FileExtensionValidator
from .validators import validate_future_data, validate_file_size
from django.conf import settings
# Create your models here.
class Evento(models.Model):
    titulo = models.CharField('titulo', max_length=100, validators=[MinLengthValidator(5)])
    data = models.DateField('data', validators=[validate_future_data])
    capacidade = models.PositiveIntegerField('capacidade', validators=[MinValueValidator(1), MaxValueValidator(500)])
    is_online = models.BooleanField('online', default=True)
    link = models.URLField('link', blank=True)
    banner = models.ImageField('banner', upload_to='eventos/',blank=True, validators=[FileExtensionValidator(['jpeg','jpg','png']),validate_file_size])
    
    def __str__(self):
        return self.titulo
