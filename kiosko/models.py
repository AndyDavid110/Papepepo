from django.contrib.auth.models import AbstractUser
from django.db import models

class UsuarioKiosko(AbstractUser):
    telefono = models.CharField(max_length=20, blank=True, null=True)
    nombre = models.CharField(max_length=15)

    def __str__(self):
        return self.username

