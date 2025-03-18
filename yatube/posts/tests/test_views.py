from django import forms
from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse   #namespace -->URL

from posts.models import Group, Post, User
# from posts.views import views

User = get_user_model()


class PostsViewsTests(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user = User.objects.create(
            username = 'testname'
        )
        cls.post = Post.objects.create(
            text = 'text test',
            author = cls.user
        )
    
    def setUp(self):
        self.guest_client = Client()

        self.authorized_client = Client()
        self.authorized_client.force_login(PostsViewsTests.user)

    #homepage
    def test_homepage_uses_correct_template_guest(self):
        """Проверка Namespace и name для главной страницы для гостя."""
        response = self.guest_client.get(reverse('posts:index'))
        self.assertTemplateUsed(response, 'groups/index.html')

    def test_homepage_show_corect_context(self):
        """Проверка актуальности главной страницы для гостя"""
        response = self.guest_client.get(reverse('posts:index'))
        first_post = response.context['page_obj'][0]
        actual_text = first_post.text
        actual_author = first_post.author
        actual_pub_date = first_post.pub_date
        actual_group = first_post.group
        self.assertEqual(actual_text, 'text test')
        self.assertEqual(actual_author, PostsViewsTests.user)
        self.assertIsNotNone(actual_pub_date)
        self.assertIsNone(actual_group)

    #create post
    def test_create_post_show_corect_context(self):
        """Проверка context с forms"""
        response = self.authorized_client.get(reverse('posts:create'))
        form_filds = {
            'text': forms.fields.CharField,   #TextField(m) --> CharField(f)
            'group': forms.fields.ChoiceField   #ForeongField(m) --> ChoiceField(f)
        }
        actual_form_fild_text  = response.context['form'].fields.get('text')
        self.assertIsInstance(actual_form_fild_text, form_filds['text'])

        actual_form_fild_group = response.context['form'].fields.get('group')
        self.assertIsInstance(actual_form_fild_group, form_filds['group'])
        

