"""
11. Testing and Deployment
Run tests:  python manage.py test
"""
# ---------- blog/tests.py ----------
from django.test import TestCase
from django.urls import reverse

from .models import Category, Post


class PostModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Tech")
        self.post = Post.objects.create(
            title="Test Post", content="Body", category=self.category
        )

    def test_str(self):
        self.assertEqual(str(self.post), "Test Post")

    def test_default_unpublished(self):
        self.assertFalse(self.post.published)


class HomeViewTest(TestCase):
    def test_home_status_code(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)


# ---------- Production settings (settings.py) ----------
# import os
#
# SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]      # Environment variables
# DEBUG = os.environ.get("DJANGO_DEBUG", "False") == "True"
# ALLOWED_HOSTS = os.environ.get("ALLOWED_HOSTS", "").split(",")
#
# # Security best practices
# SECURE_SSL_REDIRECT = True
# SESSION_COOKIE_SECURE = True
# CSRF_COOKIE_SECURE = True
# SECURE_HSTS_SECONDS = 31536000
#
# # Static files for production
# STATIC_ROOT = BASE_DIR / "staticfiles"
#
# Deployment checklist:
#   python manage.py check --deploy
#   python manage.py collectstatic
#   pip install gunicorn  ->  gunicorn mysite.wsgi:application
#   Use PostgreSQL, HTTPS, and an Nginx reverse proxy in production.
