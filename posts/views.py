from django.http import HttpRequest
from django.http.response import HttpResponse
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.decorators import login_required
from django.views.generic import UpdateView
from posts.forms import PostForm, CategoryForm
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
    posts = Post.objects.select_related('user').filter(is_active=True).order_by("-created_at")

    return render(request, "posts/posts.html", {"posts": posts})

def post_detail(request: HttpRequest, id: int) -> HttpResponse:
    post = get_object_or_404(Post, id=id)

    return render(request, "posts/post_detail.html", {"post": post})

# @login_required
def create_post(request: HttpRequest) -> HttpResponse:
    if request.user.is_anonymous:
        return redirect('login')

    form = PostForm()

    if request.method.lower() == 'post': # type: ignore
        form = PostForm(request.POST, request.FILES)

        if form.is_valid():
            form.instance.user = request.user
            form.instance.save()
            return redirect("post_list")

    categories = Category.objects.all()

    return render(request, "posts/create_post.html", context={"categories": categories, "form": form})

def category_list(request: HttpRequest):
    categories = Category.objects.all().order_by("created_at")
    return render(request, "categories/categories.html", {"categories": categories})

def create_category(request: HttpRequest) -> HttpResponse:
    if request.method.lower() == 'post':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.instance.save()
            return redirect("category_list")

    return render(request, "categories/create_category.html")

def delete_post(request: HttpRequest, id: int) -> HttpResponse:
    post = get_object_or_404(Post, id=id)
    post.delete()
    
    return redirect("post_list")

class UpdatePostView(UpdateView):
    model = Post
    template_name = 'posts/update_post.html'
    form_class = PostForm