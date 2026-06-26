from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import UsuarioKiosko

class RegistroForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = UsuarioKiosko
        fields = ('nombre', 'telefono') # Los campos que verá el usuario