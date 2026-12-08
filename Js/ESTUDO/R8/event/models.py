from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator, FileExtensionValidator
from .validators import Validade_future_date, Validade_file_size
# Create your models here.

class Event(models.Model):
    title = models.CharField(max_length=100, validators=[MinLengthValidator(5)])
    date = models.DateField(validators=[Validade_future_date])
    capacity = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(500)])
    is_online = models.BooleanField(default=False)
    link = models.URLField(blank=True)
    banner = models.ImageField(upload_to='event/', validators=[FileExtensionValidator(["jpeg", "png", "jpg"]), Validade_file_size])