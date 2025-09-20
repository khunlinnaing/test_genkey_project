from django.contrib import admin
from .models import *

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone','company','start_date', 'end_date')
    search_fields = ('name', 'phone','company',)


@admin.register(GenerateKey)
class GenerateKeyAdmin(admin.ModelAdmin):
    list_display = ('user', 'customer', 'own_key', 'status','start_date', 'end_date')
    search_fields = ('customer',)

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'message')
    search_fields = ('name', 'email', 'phone', 'message')