from django.test import Client, TestCase
from django.urls import reverse
from http import HTTPStatus

from posts.models import User

class AboutURLTests(TestCase):
    """Тестирование ручек Приложения About для гостей и авторизированных пользователей."""
    def setUp(self):
        self.guest_client = Client()
        print('Create client')

        self.user = User.objects.create(
            username = 'Username Test'
        )
        self.authorized_client = Client()
        self.authorized_client.force_login(self.user)    

    def tearDown(self):
        print('Delete client')
        
    #Author
    def test_ob_author_url_guest_exists_at_desired_location(self):
        """Проверка статуса страницы "Об авторе" для гостя."""
        response = self.guest_client.get('/about/author/') #можно сделать так
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_ob_author_url_guest(self):
        """Проверка ручки страницы "Об авторе" для гостя."""
        response = self.guest_client.get(reverse('about:author'))  
        self.assertTemplateUsed(response, 'about/author.html')

    def test_ob_author_url_authorized_user_exists_at_desired_location(self):
        """Проверка статуса страницы "Об авторе" для авторизованного пользователя."""
        response = self.authorized_client.get(reverse('about:author')) # а можно использовать reverse
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_ob_author_url_authorized_user(self):
        """Проверка ручки "Об авторе" для авторизованного пользователя."""
        response = self.authorized_client.get(reverse('about:author'))  
        self.assertTemplateUsed(response, 'about/author.html')

    # Tech
    def test_technology_url_guest_exists_at_desired_location(self):
        """Проверка статуса страницы "Технологии" для гостей."""
        response = self.guest_client.get(reverse('about:tech'))  
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_technology_url_guest(self):
        """Проверка ручки страницы "Технологии" для гостей."""
        response = self.guest_client.get(reverse('about:tech'))  
        self.assertTemplateUsed(response, 'about/tech.html')

    def test_technology_url_authorized_user_exists_at_desired_location(self):
        """Проверка статуса страницы "Технологии" для авторизованных пользователей."""
        response = self.authorized_client.get(reverse('about:tech'))  
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_technology_url_authorized_user(self):
        """Проверка ручки страницы "Технологии" для авторизованных пользователей."""
        response = self.authorized_client.get(reverse('about:tech'))  
        self.assertTemplateUsed(response, 'about/tech.html')