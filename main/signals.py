import os
from django.contrib.auth import get_user_model

def create_superuser(sender, **kwargs):
    User = get_user_model()

    username = os.getenv('DJANGO_SUPERUSER_USERNAME')
    email = os.getenv('DJANGO_SUPERUSER_EMAIL')
    password = os.getenv('DJANGO_SUPERUSER_PASSWORD')

    if not User.objects.filter(username=username).exists():
        print(f"[AUTO] Creating superuser '{username}'...")
        User.objects.create_superuser(username=username, email=email, password=password)
    else:
        print(f"[AUTO] Superuser '{username}' already exists.")
