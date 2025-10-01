from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views import View
from datetime import date
# Create your views here.

def hello(request):
    return HttpResponse('Bem-vindo ao meu blog!')

def eco(request, text):
    return HttpResponse(f"Você digitou: {text}")

def info(request):
    data = {
    "disciplina": "RAD",
     "framework": "Django",
     "semestre": "2025.2"
    }
    return JsonResponse(data)

def home(request):
    context = {
        "user": "silAs",
        "number": 10,
        "is_logged_in": True,
        "age": 21,
        "role": "admin",
        "products": [
            {"nome": "Laranja", "preco": 1.50},
            {"nome": "Maçã", "preco": 2.00},
            {"nome": "Kiwi", "preco": 2.50}
        ]

    }
    return render(request, "blog/home.html", context)

def contato(request, phone):
        context = {
            "phone": phone
        }
        return render(request, "blog/contato.html", context)

def about(request):
     return render(request, "blog/about.html")