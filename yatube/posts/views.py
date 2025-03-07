from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render 
from django.urls import reverse

from .forms import PostForm
from .models import Group, Post, User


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


@login_required
def post_create(request):
    if request.method == 'GET':
        form = PostForm()
        context = {
            'form': form,
        }
        return render(request, 'posts/create_post.html', context)
    
    if request.method == 'POST':
        form = PostForm(request.POST)

        if form.is_valid():
            post = Post()
            post.text = form['text'].data
            post.author = request.user

            if form['group'].data:
                pk = form['group'].data
                try:
                    group = get_object_or_404(Group, pk=pk)
                    post.group = group
                except Http404:
                    post.group = None
            post.save()
            kwargs = {
                'username': request.user.username
            }
            post.save()
            return redirect(reverse('posts:profile', kwargs=kwargs))
        else:
            context = {
                'form': form
            }
            return render(request, 'posts/create_post.html', context)

    raise ValueError(f'The {request.method} is the invalid method of request.' 
                     'You can use GET or POST only')      


# @login_required
# def post_edit(request, post_id):
#     post = get_object_or_404(Post, pk=post_id)
#     author = post.author
#     user = request.user
#     if user == author:
#         if request.method == 'GET':
#             data = {
#                 'text': post.text,
#                 'group': post.group
#             }
#             form = PostForm(data)
#             context = {
#                 'form': form,
#                 'is_edit': True,
#                 'post_id': post_id
#             }
#             return render(request, 'posts/create_post.html', context)
#     else: 
#         return redirect(reverse('posts:post_detail', kwargs={'post_id': post_id}))
#     raise ValueError(f'Error in post_edit{user}')

@login_required
def post_edit(request, post_id):
    post = get_object_or_404(Post,pk=post_id)
    author = post.author
    user = request.user
    
    if user != author:
        return redirect(reverse('posts:post_detail', kwargs = {'post_id':post_id}))
    
    if request.method == 'GET':
            data = {
                'text': post.text,
                'group': post.group
            }
            form = PostForm(data)
            context = {
                'form': form,
                'is_edit': True,
                'post_id': post_id
            }
            return render(request, 'posts/post_update.html', context)
    
    if request.method == 'POST':    #post
        form = PostForm(request.POST)
        if form.is_valid():
            post.text = form['text'].data
            pk = form['group'].data
            if pk:
                try:
                    group = get_object_or_404(Group, pk=int(pk))
                    post.group = group
                except Http404:
                    post.group = None
            else:
                post.group = None

            post.save()
            return redirect(reverse('posts:profile', kwargs={'username':author.username}))
        else:
            return render(request, 'posts/post_update.html', {'form':form})
    raise ValueError(f'The {request.method} is not allowd for editida post')
