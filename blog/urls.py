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
    hello_world, me, post_detail, post_list, create_post, 
    delete_post, category_list, create_category, UpdatePostView
)
from users.views import  register, login_view, logout_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hello/', hello_world),
    path('me/', me),
    path('posts/', post_list, name='post_list'),
    path('categories/', category_list, name='category_list'),
    path('posts/<int:id>/', post_detail, name='post_detail'),
    path('posts/create/', create_post, name='post_create'),
    path('posts/delete/<int:id>/', delete_post, name='post_delete'),
    path('category/create/', create_category, name='category_create'),
    path('users/register', register, name='register'),
    path('users/login', login_view, name='login'),
    path('users/logout', logout_view, name='logout'),
    path("posts/<int:pk>/update", UpdatePostView.as_view(), name="edit_post"),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)