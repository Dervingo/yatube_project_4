from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    template = 'index.html'
    return render(request, template) 


def group_list(request):
    return HttpResponse('List groups')


def group_posts(request, slug):
    return HttpResponse('list posts groups')

