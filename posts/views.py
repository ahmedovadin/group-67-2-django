from django.http import HttpRequest
from django.shortcuts import render, redirect
from django.http.response import HttpResponse
from django.shortcuts import get_object_or_404

from posts.models import Post, Category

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
        category_id = request.POST.get('category')

        post = Post.objects.create(title=title, description=description, image=image, category_id=category_id)
        return redirect("post_list")

    categories = Category.objects.all()

    return render(request, "posts/create_post.html", {"categories": categories})

def category_list(request: HttpRequest):
    categories = Category.objects.all().order_by("created_at")
    return render(request, "categories/categories.html", {"categories": categories})

def create_category(request: HttpRequest) -> HttpResponse:
    if request.method.lower() == 'post':
        name = request.POST.get('name')

        category = Category.objects.create(name=name)
        return redirect("category_list")

    return render(request, "categories/create_category.html")
