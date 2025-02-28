from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator

from .models import Post, Group

MAX_POSTS_ON_PAGE = 10

def index(request):
    posts = Post.objects.order_by('-pub_date')
    paginator = Paginator(posts, MAX_POSTS_ON_PAGE)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
    }
    return render(request, 'groups/index.html', context)


def group_list(request):
    groups = Group.objects.all()
    context = {
        'groups': groups
    }
    return render(request, 'groups/group_list.html', context)


def group_posts(request, slug):
    group = get_object_or_404(Group, slug=slug)
    # posts = Post.objects.filter(group=group).order_by('-pub_date')[:10]
    posts = group.posts.order_by('-pub_date')
    paginator = Paginator(posts, MAX_POSTS_ON_PAGE)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    context = {
        'group': group,
        'page_obj': page_obj,
    }
    return render(request, 'groups/group_posts.html', context)

