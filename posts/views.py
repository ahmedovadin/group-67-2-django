from django.http import HttpRequest
from django.shortcuts import render, redirect
from django.http.response import HttpResponse
from django.shortcuts import get_object_or_404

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
    posts = Post.objects.filter(is_active=True).order_by("created_at")

    return render(request, "posts/posts.html", {"posts": posts})

def post_detail(request: HttpRequest, id: int) -> HttpResponse:
    post = get_object_or_404(Post, id=id)

    return render(request, "posts/post_detail.html", {"post": post})

def create_post(request: HttpRequest) -> HttpResponse:
    if request.method.lower() == 'post':
        title = request.POST.get('title')
        description = request.POST.get('description')
        image = request.FILES.get('image')

        post = Post.objects.create(title=title, description=description, image=image)
        return redirect("post_list")

    return render(request, "posts/create_post.html")