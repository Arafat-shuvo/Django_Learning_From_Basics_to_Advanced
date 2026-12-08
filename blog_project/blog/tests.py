from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Category, Post


class BlogTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user('arafat', password='pass12345')
        cls.other = User.objects.create_user('other', password='pass12345')
        cls.category = Category.objects.create(name='Tech')
        cls.post = Post.objects.create(
            title='Hello', content='First post', author=cls.user, category=cls.category
        )

    def test_post_str(self):
        self.assertEqual(str(self.post), 'Hello')

    def test_list_view(self):
        response = self.client.get(reverse('post_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Hello')

    def test_search(self):
        response = self.client.get(reverse('post_list'), {'q': 'zzzz'})
        self.assertNotContains(response, 'First post')

    def test_detail_view(self):
        response = self.client.get(self.post.get_absolute_url())
        self.assertEqual(response.status_code, 200)

    def test_create_requires_login(self):
        response = self.client.get(reverse('post_create'))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('post_create')}")

    def test_create_post(self):
        self.client.login(username='arafat', password='pass12345')
        response = self.client.post(
            reverse('post_create'),
            {'title': 'New post', 'content': 'Body text', 'category': self.category.pk, 'published': 'on'},
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Post.objects.count(), 2)

    def test_other_user_cannot_edit(self):
        self.client.login(username='other', password='pass12345')
        response = self.client.get(reverse('post_update', kwargs={'pk': self.post.pk}))
        self.assertEqual(response.status_code, 403)
