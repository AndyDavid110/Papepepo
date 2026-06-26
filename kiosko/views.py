from django.shortcuts import render
from django.views.generic import CreateView
from .forms import RegistroForm

class RegistroUsuarioView(CreateView):
    form_class = RegistroForm
    success_url = render('login')
    template_name = 'usuarios/registro.html'