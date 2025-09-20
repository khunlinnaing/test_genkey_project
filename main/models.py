from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

from django.contrib.auth.hashers import make_password
import uuid

def generate_secure_key():
    random_string = str(uuid.uuid4())
    return make_password(random_string)


SUBSCRIPTIONS = {
    1: '1 month'
}

for i in range(2, 10):
    SUBSCRIPTIONS[i] = f"{i} months"

class Customer(models.Model):
    name = models.CharField(max_length=255, unique=True)
    phone = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    subscriptions = models.IntegerField(choices=SUBSCRIPTIONS, default=1)
    start_date = models.DateField(default=timezone.localdate())
    end_date = models.DateField(default=timezone.localdate())
    secret_key = models.CharField(max_length=1000, unique=True, default=generate_secure_key)
    def __str__(self):
        return self.name

class GenerateKey(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='create_by')
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='key_owner')
    own_key = models.CharField(max_length=255)
    status = models.BooleanField(default=True)
    start_date = models.DateTimeField(default=timezone.now)
    end_date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return str(self.id)


class ContactMessage(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=255, default='')
    message = models.TextField()
