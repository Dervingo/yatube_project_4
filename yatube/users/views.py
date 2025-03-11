from django.contrib.auth.views import PasswordChangeView
from django.core.mail import send_mail
from django.shortcuts import render
from django.views.generic import CreateView
from django.urls import reverse_lazy

from .forms import CreationForm


class SignUp(CreateView):
    form_class = CreationForm
    template_name = 'users/signup.html' 
    success_url = reverse_lazy('posts:index')


send_mail(
    'Тема письма',
    'Текст письма.',
    'from@example.com', # Это поле "От кого"
    ['to@example.com'], # Это поле "Кому" (можно указать список адресов)
    fail_silently=False, # Сообщать об ошибках («молчать ли об ошибках?»)
)