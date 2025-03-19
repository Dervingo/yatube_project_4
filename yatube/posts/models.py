from django.db import models
from django.contrib.auth import get_user_model

from pytils.translit import slugify

MAX_LENGTH_SLUG = 100
MAX_LENGTH_TEXT = 50
MAX_LENGTH_TITLE = 100
MAX_LENGTH_DESCRIPTION = 500
MAX_LENGTH_TEXT_POST = 200

User = get_user_model() 


class Group(models.Model):
    title = models.CharField(
        unique=True,
        max_length=MAX_LENGTH_TITLE,
        verbose_name='Название группы',
        help_text='Размер поля не должен превышать 100 символов.'
    )
    slug = models.SlugField(
        unique=True,
        max_length=MAX_LENGTH_SLUG,
        blank=True, 
        null=True,
        verbose_name='Краткий тег группы',
        help_text=('Поле не обязательное для заполнения, '
                    'оно может сгенирироваться само.')
        )
    description = models.TextField(
        max_length=MAX_LENGTH_DESCRIPTION,
        verbose_name='Описание поста',
        help_text='Описание поста не должно содержать не более 500 символов.'
    )

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)[:MAX_LENGTH_SLUG]
        super().save(*args, **kwargs)

    class Meta:
        ordering = ('title', )
        verbose_name = 'Группа'
        verbose_name_plural = 'Группы'

    def __str__(self):
        return self.title


class Post(models.Model):
    text = models.TextField(
        max_length=MAX_LENGTH_TEXT_POST,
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
        on_delete=models.SET_NULL,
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
        return f'{self.text[:MAX_LENGTH_TEXT]}, {self.pub_date}, {self.author}'
