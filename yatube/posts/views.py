from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.http import HttpResponse

from .models import Post, Group, User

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


def profile(request, username):
    user = get_object_or_404(User, username=username)
    posts = user.posts.all()
    paginator = Paginator(posts, MAX_POSTS_ON_PAGE)
    number_page = request.GET.get('page')
    page_obj = paginator.get_page(number_page)
    number_of_posts = len(posts)
    context = {
        'page_obj': page_obj,
        'author': user,
        'number_of_posts': number_of_posts,
    }
    return render(request, 'posts/profile.html', context)


def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    author = post.author
    number_of_posts = author.posts.count()
    context = {
        'author': author,
        'post': post,
        'number_of_posts': number_of_posts,
    }
    return render(request, 'posts/post_detail.html', context)

def post_create(request):
    return HttpResponse('Создайте новый пост')