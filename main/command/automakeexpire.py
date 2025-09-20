from ..models import GenerateKey
from django.utils import timezone

def update_status_genkey():
    today = timezone.localdate()
    GenerateKey.objects.filter(
        status=True,
        end_date__date=today
    ).update(status=False)
