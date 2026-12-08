# Django Models and ORM

Models define the structure of application data. Django's ORM maps model classes to database tables.

## Define a model

```python
from django.db import models

class Article(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
```

## Create and apply migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

Migrations are versioned schema changes. Review generated migrations before applying them to important environments.

## Query examples

```python
Article.objects.create(title="First", body="Hello")
Article.objects.filter(title__icontains="first")
Article.objects.order_by("-created_at")
Article.objects.get(pk=1)
```

`filter()` returns a QuerySet; `get()` expects exactly one match and raises exceptions otherwise.

## Practice

1. Add a published boolean field.
2. Filter published articles.
3. Add an author relationship and query related records.