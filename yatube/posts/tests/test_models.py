from django.test import TestCase


from posts.models import Group, MAX_length_slug


class GroupModelTest(TestCase):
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
        cls.group_title_with_lenght_move_100 = Group.objects.create(
            title='a' * 110,
            description = 'Описание'
        )

    def test_group_title_label(self):
        group = GroupModelTest.group
        verbose = group._meta.get_field('title').verbose_name
        self.assertEqual(verbose, 'Название группы')

    def test_group_title_help_text(self):
        group = GroupModelTest.group
        verbose = group._meta.get_field('title').help_text
        self.assertEqual(verbose, 'Размер поля не должен превышать 100 символов.')

    def test_object_name_is_title_fild(self):
        group = GroupModelTest.group
        expected_object_name = group.title
        self.assertEqual(expected_object_name, str(group))

    def test_group_setup_slug_by_title(self):
        group = GroupModelTest.group_without_slug
        actual_group_slug = group.slug
        self.assertEqual(actual_group_slug, 'zagolovok1')

    def test_group_setup_slug_by_title_move_100(self):
        group = GroupModelTest.group_title_with_lenght_move_100
        actual_length_slug = len(group.slug)
        excepted_length_slug = MAX_length_slug 
        self.assertEqual(actual_length_slug, excepted_length_slug)