from django.utils import timezone
from django.core.exceptions import ValidationError

def validate_future_date(value):
    if value < timezone.localdate():
        raise ValidationError(
            'A data nao pode ser anterior a atual! recebido: %(value)s',
            params={'value':value}
        )
        
def validate_file_size(value):
    if value.size > 2 * 1024 * 1024:
        raise ValidationError(
            'O tamanho maximo e 2MB! recebido: %(value)s',
            params={'value':value}
        )