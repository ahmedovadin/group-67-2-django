from django.http import HttpRequest
from django.shortcuts import render
from django.http.response import HttpResponse

from posts.models import Post

# Create your views here.

def hello_world(request: HttpRequest):
    return HttpResponse("<h1>Hello World!</h1>")


def me(request: HttpRequest):
    name = request.GET.get('name')

    if not name:
        name = 'John'

    return HttpResponse(f"<h1>Hello {name}!</h1>")

def post_list(request: HttpRequest):
    posts = Post.objects.filter(is_active=True)

    return render(request, "posts/posts.html", {"posts": posts})

def post_detail(request: HttpRequest, id: int) -> HttpResponse:
    post = Post.objects.get(id=id)

    return render(request, "posts/post_detail.html", {"post": post})