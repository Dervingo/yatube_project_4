from django.test import Client, TestCase
from http import HTTPStatus

from posts.models import User

class PostsURLTests(TestCase):
    """"""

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
    
    def tearDown(self):
        print('Delete client')

    def test_homepage_url_exists_desired_location(self):
        """"""
        # Делаем запрос к главной странице и проверяем статус
        response = self.guest_client.get('/')
        # Утверждаем, что для прохождения теста код должен бытьравен 200
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_homepage_url_exists_corect_template(self):
        """"""
        response = self.guest_client.get('/')
        self.assertTemplateUsed(response, 'groups/index.html')

    def test_homepage_url_exists_at_desircol_location_authorized_anonymous(self):
        """"""
        response = self.authorized_client.get('/')
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_homepage_url_exists_corect_template_authorized_client(self):
        """"""
        response = self.authorized_client.get('/')
        self.assertTemplateUsed(response, 'groups/index.html')



        
