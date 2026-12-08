from django.core.exceptions import ValidationError
from django.utils import timezone

def Validade_future_date(value):
    if value < timezone.localdate():
        raise ValidationError(
            'Não pode ser uma data passada! Recebido:: %(value)s', 
            params={'value':value}
        )

def Validade_file_size(value):
    if value.size > 2 * 1024 *1024:
        raise ValidationError (
            'O tamanho maximo e 2MB!'
        )