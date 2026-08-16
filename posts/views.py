from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from posts.forms import PostForm, CategoryForm
from posts.models import Post, Category

# Create your views here.

class HelloWorldView(View):
    def get(self, request: HttpRequest) -> HttpResponse:
        return HttpResponse("<h1>Hello World!</h1>")

class MeView(View):
    def get(self, request: HttpRequest) -> HttpResponse:
        name = request.GET.get('name') or 'John'
        return HttpResponse(f"<h1>Hello {name}!</h1>")

class PostListView(ListView):
    model = Post
    template_name = "posts/posts.html"
    context_object_name = "posts"

    def get(self, request, *args, **kwargs):
        if request.user.is_anonymous:
            return redirect('login')
        return super().get(request, *args, **kwargs)

    def get_queryset(self):
        return Post.objects.select_related('user').filter(is_active=True).order_by("-created_at")

class PostDetailView(DetailView):
    model = Post
    template_name = "posts/post_detail.html"
    context_object_name = "post"
    pk_url_kwarg = "id"

    def get(self, request, *args, **kwargs):
        if request.user.is_anonymous:
            return redirect('login')
        return super().get(request, *args, **kwargs)


class CreatePostView(CreateView):
    model = Post
    form_class = PostForm
    template_name = "posts/create_post.html"
    success_url = reverse_lazy("post_list")

    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        if request.user.is_anonymous:
            return redirect('login')
        return super().post(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = Category.objects.all()
        return context

class CategoryListView(ListView):
    model = Category
    template_name = "categories/categories.html"
    context_object_name = "categories"

    def get(self, request, *args, **kwargs):
        if request.user.is_anonymous:
            return redirect('login')
        return super().get(request, *args, **kwargs)

    def get_queryset(self):
        return Category.objects.all().order_by("created_at")


class CreateCategoryView(CreateView):
    model = Category
    form_class = CategoryForm
    template_name = "categories/create_category.html"
    success_url = reverse_lazy("category_list")

    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        if request.user.is_anonymous:
            return redirect('login')
        return super().post(request, *args, **kwargs)

class DeletePostView(View):
    def get(self, request, id):
        if request.user.is_anonymous:
            return redirect('login')
        post = get_object_or_404(Post, id=id)
        post.delete()
        return redirect('post_list')

    def post(self, request, id):
        return self.get(request, id)

class UpdatePostView(UpdateView):
    model = Post
    template_name = 'posts/update_post.html'
    form_class = PostForm