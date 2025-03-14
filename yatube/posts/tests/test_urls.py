from django.test import Client, TestCase


class StaticURLTests(TestCase):
    def setUp(self):
        # Устанавливаем данные для тестирования
        # Создаём экземпляр клиента. Он неавторизован.
        self.guest_client = Client()
        print('Create client')
    
    def tearDown(self):
        print('Delete client')

    def test_homepage(self):
        # Делаем запрос к главной странице и проверяем статус
        response = self.guest_client.get('/')
        # Утверждаем, что для прохождения теста код должен бытьравен 200
        self.assertEqual(response.status_code, 200)

    # def test_index(self):
    #     response = self.guest_client.get('/')
    #     self.assertEqual(response.status_code, 200)

    #     excepted_title = 'Последние обновления на сайте'
    #     self.assertIn(excepted_title, response.content)    #не работает
        
