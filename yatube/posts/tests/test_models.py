from django.test import TestCase


from posts.models import Group


class GroupModelTest(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.group = Group.objects.create(
            title='Название',
            description='Описание',
            slug='slug-1'
        )

    def test_title_label(self):
        group = GroupModelTest.group
        verbose = group._meta.get_field('title').verbose_name
        self.assertEqual(verbose, 'Название группы')

    def test_title_help_text(self):
        group = GroupModelTest.group
        verbose = group._meta.get_field('title').help_text
        self.assertEqual(verbose, 'Размер поля не должен превышать 100 символов.')

    def test_object_name_is_title_fild(self):
        group = GroupModelTest.group
        expected_object_name = group.title
        self.assertEqual(expected_object_name, str(group))

