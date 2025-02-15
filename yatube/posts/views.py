from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    context = {
            'posts': 'groups/index.html',
        }
    return render(request, 'groups/index.html', context)


def group_list(request):
    return render(request, 'groups/group_list.html')

def group_posts(request, slug):
    return HttpResponse('list posts groups')

