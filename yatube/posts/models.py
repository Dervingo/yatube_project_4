from django.db import models
from django.contrib.auth import get_user_model


User = get_user_model() 


class Group(models.Model):
    title = models.CharField(
        max_length=100,
        verbose_name='Название группы',
        help_text='Размер поля не должен превышать 100 символов.'
    )
    slug = models.SlugField(
        unique=True,
        verbose_name='Краткий тег группы',
        max_length=10,
        help_text='Тег не должен содержать не более 10 символов.'
        )
    description = models.TextField(
        max_length=500,
        verbose_name='Описание поста',
        help_text='Описание поста не должно содержать не более 500 символов.'

    )
    class Meta:
        ordering = ('title', )
        verbose_name = 'Группа'
        verbose_name_plural = 'Группы'

    def __str__(self):
        return self.title


class Post(models.Model):
    text = models.TextField(
        max_length=200,
        verbose_name='Текст поста',
        help_text='Текстовое поле, размер не превышает 200 символов.'
    )
    pub_date = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата публикации'
    )
    author = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='posts',
        verbose_name='Автор поста'
    )
    group = models.ForeignKey(
        Group, 
        on_delete=models.DO_NOTHING, 
        blank=True, 
        null=True,
        related_name='posts',
        verbose_name='Название группы',
        help_text='Необязательное поле. Длина названия не более 100 символов'
    )

    class Meta:
        ordering=('-pub_date',)
        verbose_name='Пост'
        verbose_name_plural='Посты'

    def __str__(self):
        return f'{self.text[:50]}, {self.pub_date}, {self.author}'
