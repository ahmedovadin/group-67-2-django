from django import forms
from django.contrib.auth.models import User
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.contrib.auth import login,logout
from django.views import View
from django.views.generic import CreateView, FormView
from users.forms import UserForm, LoginForm

class RegisterView(CreateView):
    model = User
    form_class = UserForm
    template_name = "users/register.html"
    success_url = reverse_lazy("post_list")

    def form_valid(self, form):
        form.instance.set_password(form.cleaned_data['password'])
        form.instance.save()

        login(self.request, form.instance)
        return redirect(self.success_url)

class LoginView(FormView):
    form_class = LoginForm
    template_name = "users/login.html"
    success_url = reverse_lazy("post_list")

    def form_valid(self, form):
        username = form.cleaned_data['username']
        password = form.cleaned_data['password']

        user = get_object_or_404(User, username=username)

        if user.check_password(password):
            login(self.request, user)
            return redirect(self.success_url)

        form.add_error('password', forms.ValidationError('wrong password or login'))
        return self.form_invalid(form)

class LogoutView(View):
    def post(self, request: HttpRequest) -> HttpResponse:
        logout(request)
        return redirect('post_list')