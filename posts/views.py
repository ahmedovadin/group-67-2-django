from django.http import HttpRequest
from django.shortcuts import render
from django.http.response import HttpResponse

# Create your views here.

def hello_world(request: HttpRequest):
    return HttpResponse("<h1>Hello World!</h1>")


def me(request: HttpRequest):
    name = request.GET.get('name')

    if not name:
        name = 'John'

    return HttpResponse(f"<h1>Hello {name}!</h1>")