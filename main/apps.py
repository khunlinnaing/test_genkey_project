import sys
from django.apps import AppConfig
from django.db.models.signals import post_migrate

class MainConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'main'

    def ready(self):
        from .signals import create_superuser
        from .command.automakeexpire import update_status_genkey
        post_migrate.connect(create_superuser, sender=self)
        if 'runserver' in sys.argv:
            update_status_genkey()
