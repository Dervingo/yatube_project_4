from django.test import Client, TestCase
from http import HTTPStatus

from posts.models import User, Group

class PostsURLTests(TestCase):
    """Тестирование ручек Приложения Posts для гостей и авторизированных пользователей."""
    def setUp(self):
        # Устанавливаем данные для тестирования
        # Создаём экземпляр клиента. Он неавторизован.
        self.guest_client = Client()
        print('Create client')

        self.user = User.objects.create(
            username = 'Username Test'
        )
        self.authorized_client = Client()
        self.authorized_client.force_login(self.user)    

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.group = Group.objects.create(
            title = 'Groupname test',
            slug = 'test-1',
            description = 'Description'
        )

    def tearDown(self):
        print('Delete client')

    #homepage
    def test_homepage_url_exists_desired_location(self):
        """Проверка статуса homepage"""
        # Делаем запрос к главной странице и проверяем статус
        response = self.guest_client.get('/')
        # Утверждаем, что для прохождения теста код должен быть равен 200
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_homepage_url_exists_corect_template(self):
        """Проверка ручки homepage для гостя."""
        response = self.guest_client.get('/')
        self.assertTemplateUsed(response, 'groups/index.html')

    def test_homepage_url_exists_at_desircol_location_authorized_anonymous(self):
        """Проверка статуса ручки homepage для не авторизированного гостя."""
        response = self.authorized_client.get('/')
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_homepage_url_exists_corect_template_authorized_client(self):
        """Проверка ручки на homepage для авторизированного пользователя."""
        response = self.authorized_client.get('/')
        self.assertTemplateUsed(response, 'groups/index.html')
    
    #slug
    def test_grouppage_url_groupslug_guest_exists_at_desircol_location(self):
        """Проверка статуса ручки на slug для гостя."""
        response = self.guest_client.get(f'/group/{PostsURLTests.group.slug}/')
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_test_grouppage_url_groupslug_guest_(self):
        """Проверка ручки на slug для гостя."""
        response = self.guest_client.get(f'/group/{PostsURLTests.group.slug}/')
        self.assertTemplateUsed(response, 'groups/group_posts.html')

    def test_grouppage_url_groupslug_authorized_user_exists_at_desircol_location(self):
        """Проверка статуса ручки на slug для авторизованного пользователя."""
        response = self.authorized_client.get(f'/group/{PostsURLTests.group.slug}/')
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_test_grouppage_url_groupslug_authorized_user(self):
        """Проверка ручки на slug для авторизованного пользователя."""
        response = self.authorized_client.get(f'/group/{PostsURLTests.group.slug}/')
        self.assertTemplateUsed(response, 'groups/group_posts.html')

    #create post
    def test_create_post_url_redirect_guest(self):
        """Проверка статуса по созданию поста для гостя."""
        response = self.guest_client.get('/create/')
        self.assertEqual(response.status_code, HTTPStatus.FOUND)
    
    def test_create_post_url_redirect_guest_on_login(self):
        """проверка ручки по созданию сайта для гостя."""
        response = self.guest_client.get('/create/', follow=True)
        self.assertRedirects(response, '/auth/login/?next=/create/')

    def test_create_post_url_redirect_authorized(self):
        """Проверка статуса по созданию поста для авторизованного пользователя."""
        response = self.authorized_client.get('/create/')
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_create_post_url_redirect_template_authorized(self):
        """Проверка ручки по созданию поста для авторизованного пользователяю."""
        response = self.authorized_client.get('/create/')
        self.assertTemplateUsed(response, 'posts/create_post.html')
        
