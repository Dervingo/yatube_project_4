from django.test import TestCase

from posts.models import Group, MAX_length_slug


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

        super().setUpClass()
        cls.group_without_slug = Group.objects.create(
            title='Заголовок1',
            description='Описание'
        )

        super().setUpClass()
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
        excepted_length_slug = MAX_length_slug 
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
