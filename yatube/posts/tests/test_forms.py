from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse

from posts.forms import PostForm
from posts.models import Post

User = get_user_model()


class PostFormTests(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.form = PostForm()

    def setUp(self):
        self.guest_client = Client
        self.user = User.objects.create(
            username = 'test-user'
        )
        self.authorized_client = Client()
        self.authorized_client.force_login(self.user)

    #form
    def test_post_form(self):
        """Провекра форм для приложение posts."""
        count_posts = Post.objects.count()
        form_data = {
            'text': 'text text'
        }
        response = self.authorized_client.post(reverse('posts:create'), data=form_data, follow=True)
        #Проверка redirectt
        self.assertRedirects(response, reverse('posts:profile', kwargs={'username':self.user.username}))
        #Добавление новой записи
        actual_count_posts = Post.objects.count()
        self.assertEqual(actual_count_posts, count_posts + 1)
        #проверка корректности записи в бд
        self.assertTrue(
            Post.objects.filter(
                text ='text text',
                group = None
            ).exists()
        )


