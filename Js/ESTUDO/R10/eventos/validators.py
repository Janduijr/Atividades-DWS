from django.utils import timezone
from django.forms import ValidationError

def validate_future_date(value):
    if value < timezone.localdate():
        raise ValidationError(
            'A data nao pode ser anterior ao dia atual! racebido: %(value)s',
            params={'value':value}
        )