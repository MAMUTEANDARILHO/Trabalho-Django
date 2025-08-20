# views.py
from django.shortcuts import render

def home(request):
    return render(request, 'home.html', {'body_class': 'home'})

def sobre(request):
    return render(request, 'sobre.html', {'body_class': 'sobre'})

def contato(request):
    return render(request, 'contato.html', {'body_class': 'contato'})
