from django.core.exceptions import ValidationError
from django.utils import timezone

def validade_future_date(value):
    if value < timezone.localdate():
        raise ValidationError(
            'A data nao pode ser anterior a data atual! recebido: %(value)s',
            params={'value':value}
        )

def validade_file_size(value):
    if value.size > 2 * 1024 * 1024:
        raise ValidationError(
            'O arquivo pode ter no maximo 2MB! recebido: %(value)s',
            params={'value':value.size}
        )