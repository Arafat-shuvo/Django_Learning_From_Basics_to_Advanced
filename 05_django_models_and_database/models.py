"""
05. Django Models and Database
File location: blog/models.py

Migrations:
    python manage.py makemigrations
    python manage.py migrate
"""
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="posts")

    def __str__(self):
        return self.title


# ---- Database configuration (settings.py) ----
# SQLite (default):
# DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}}
#
# PostgreSQL:
# DATABASES = {"default": {
#     "ENGINE": "django.db.backends.postgresql",
#     "NAME": "mydb", "USER": "postgres", "PASSWORD": "secret",
#     "HOST": "localhost", "PORT": "5432",
# }}

# ---- CRUD with the ORM (python manage.py shell) ----
# Create:  cat = Category.objects.create(name="Tech")
#          Post.objects.create(title="Hello", content="First post", category=cat)
# Read:    Post.objects.all()
#          Post.objects.get(id=1)
#          Post.objects.filter(published=True).order_by("-created_at")
# Update:  p = Post.objects.get(id=1); p.title = "Updated"; p.save()
# Delete:  Post.objects.get(id=1).delete()
