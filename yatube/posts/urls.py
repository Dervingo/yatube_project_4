from django.contrib import admin
from django.urls import path

from posts import views

app_name = 'posts'

urlpatterns = [
    path('', views.index, name='index'),
    path('group/', views.group_list, name = 'posts_group_list'),
    path('group/<slug:slug>/', views.group_posts, name = 'posts_group_detail'),

    path('profile/<str:username>/', views.profile, name='profile'),
    path('posts/<int:post_id>/', views.post_detail, name='post_detail'),
    # path('posts/<str:username>', views.profile, name='profile'),
]
