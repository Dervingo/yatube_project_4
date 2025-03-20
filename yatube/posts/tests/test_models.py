from django.test import TestCase, Client

from posts.models import Group, Post, User, MAX_LENGTH_SLUG, MAX_LENGTH_TEXT


class GroupModelTests(TestCase):
    """Тестовый набор для тестирования модели Group."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.group = Group.objects.create(
            title='Заголовок',
            description='Описание',
            slug='slug-1'
        )

        cls.group_without_slug = Group.objects.create(
            title='Заголовок1',
            description='Описание'
        )

        cls.group_title_with_lenght_more_100 = Group.objects.create(
            title='a' * 110,
            description='Описание'
        )

    def test_object_name_is_title_fild(self):
        """Проверка, что строковое представление объекта совпадает с его полем title."""
        group = GroupModelTests.group
        expected_object_name = group.title
        self.assertEqual(expected_object_name, str(group))

    #title
    def test_group_title_label(self):
        """Проверка, что verbose_name будет равно строке 'Название группы'."""
        group = GroupModelTests.group
        verbose = group._meta.get_field('title').verbose_name
        self.assertEqual(verbose, 'Название группы')

    def test_group_title_help_text(self):
        """Проверка, что help_text будет равно строке 'Размер поля не должен превышать 100 символов.'"""
        group = GroupModelTests.group
        verbose = group._meta.get_field('title').help_text
        self.assertEqual(verbose, 'Размер поля не должен превышать 100 символов.')

    #slug
    def test_group_setup_slug_by_title(self):
        """Проверка, что при создании группы без slug, то slug автоматически генерируется на основе title."""
        group = GroupModelTests.group_without_slug
        actual_group_slug = group.slug
        self.assertEqual(actual_group_slug, 'zagolovok1')

    def test_group_setup_slug_by_title_more_100(self):
        """Проверка, что длина slug для группы соответствует const, заданной в MAX_length_slug."""
        group = GroupModelTests.group_title_with_lenght_more_100
        actual_length_slug = len(group.slug)
        excepted_length_slug = MAX_LENGTH_SLUG
        self.assertEqual(actual_length_slug, excepted_length_slug)

    def test_group_slug_verbose_name(self):
        """Проверка verbose_name поля slug"""
        group = GroupModelTests.group
        actual_verbose_name = group._meta.get_field('slug').verbose_name
        expected_verbose_name = 'Краткий тег группы'
        self.assertEqual(actual_verbose_name, expected_verbose_name)

    def test_group_slug_help_text(self):
        """Проверка help_text поля slug."""
        group = GroupModelTests.group
        help_text = group._meta.get_field('slug').help_text
        expected_help_text = (
            'Поле не обязательное для заполнения, '
            'оно может сгенирироваться само.'
        )
        self.assertEqual(help_text, expected_help_text)

    #description
    def test_description_verbose_name(self):
        """Проверка verbose_name для поля description"""
        group = GroupModelTests.group
        verbose_name = group._meta.get_field('description').verbose_name
        expected_verbose_name = 'Описание поста'
        self.assertEqual(verbose_name, expected_verbose_name)

    def test_description_help_text(self):
        """ПРоверка help_text для поля description"""
        group = GroupModelTests.group
        help_text = group._meta.get_field('description').help_text
        expected_help_text = (
            'Описание поста не должно '
            'содержать не более 500 символов.'
        )
        self.assertEqual(help_text, expected_help_text)


class PostModelsTests(TestCase):
    """Тестовый набор для тестирования модели Post."""
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.group = Group.objects.create(
            title='Test Group', 
            slug='test-group', 
            description='Test description'
        )
        cls.user = User.objects.create_user(
            username='Username Test',
            password='testpassword'  
        )
        cls.post = Post.objects.create(
            text='Test text',
            author=cls.user,
            group=cls.group
        )

    def setUp(self):
        self.guest_client = Client()
        print('Create client')

        self.authorized_client = Client()
        self.authorized_client.force_login(self.user)

    def tearDown(self):
        print('Delete client')

    def test_str_method(self):
        """Тест на корректность работы метода __str__"""
        post = Post.objects.create(
            text='Тестовый текст поста',
            author=self.user,
            group=self.group
        )
        expected_str = f'{post.text[:MAX_LENGTH_TEXT]}, {post.pub_date}, {post.author}'
        self.assertEqual(str(post), expected_str)

    #text
    def test_post_text_verbose_name(self):
        """Проверка, что verbose_name будет равно строке 'Текст поста'."""
        post = PostModelsTests.post
        verbose_name = post._meta.get_field('text').verbose_name
        expected_verbose_name = 'Текст поста'
        self.assertEqual(verbose_name, expected_verbose_name)

    def test_post_text_help(self):
        """Проверка, что text_help будет равно строке 'Текстовое поле, размер не превышает 200 символов.'."""
        post = PostModelsTests.post
        verbose_name = post._meta.get_field('text').help_text
        expected_verbose_name = 'Текстовое поле, размер не превышает 200 символов.'
        self.assertEqual(verbose_name, expected_verbose_name)

    #group
    # def test_post_group_verbose_name(self):
    #     """Проверка, что verbose_name for group бдует равно строке 'Название группы'."""
    #     group = PostModelsTests.group
    #     verbose_name = group._meta.get_field('group').verbose_name
    #     expected_verbose_name = 'Название группы'
    #     self.assertEqual(verbose_name, expected_verbose_name)

    # def test_post_group_help_text(self):
    #     """Проверка, что help_text будет равно строке 'Необязательное поле. Длина названия не более 100 символов'."""
    #     group = PostModelsTests.group
    #     verbose_name = group._meta.get_field('group').help_text
    #     expected_verbose_name = 'Необязательное поле. Длина названия не более 100 символов'
    #     self.assertEqual(verbose_name, expected_verbose_name)

    #author
    def test_post_author_verbose_name(self):
        """Проверкаб что verbose_name совпадает со строкой 'Автор поста'."""
        post = PostModelsTests.post
        verbose_name = post._meta.get_field('author').verbose_name 
        expected_verbose_name='Автор поста'
        self.assertEqual(verbose_name, expected_verbose_name)




