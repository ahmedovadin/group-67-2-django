"""
URL configuration for blog project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from posts.views import (
    HelloWorldView,
    MeView,
    PostListView,
    PostDetailView,
    CreatePostView,
    UpdatePostView,
    DeletePostView,
    CategoryListView,
    CreateCategoryView,
)
from users.views import RegisterView, LoginView, LogoutView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hello/', HelloWorldView.as_view(), name='hello_world'),
    path('me/', MeView.as_view()),
    path('posts/', PostListView.as_view(), name='post_list'),
    path('categories/', CategoryListView.as_view(), name='category_list'),
    path('posts/<int:id>/', PostDetailView.as_view(), name='post_detail'),
    path('posts/create/', CreatePostView.as_view(), name='post_create'),
    path('posts/delete/<int:id>/', DeletePostView.as_view(), name='post_delete'),
    path('category/create/', CreateCategoryView.as_view(), name='category_create'),
    path('users/register', RegisterView.as_view(), name='register'),
    path('users/login',  LoginView.as_view(), name='login'),
    path('users/logout', LogoutView.as_view(), name='logout'),
    path("posts/<int:pk>/update", UpdatePostView.as_view(), name="edit_post")
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)