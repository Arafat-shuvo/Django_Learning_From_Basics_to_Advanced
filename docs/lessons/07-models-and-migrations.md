# Models and Migrations

## Overview

Models describe data; migrations version schema changes so databases can be updated consistently.

## Example

```python
class Article(models.Model):
    title = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

python manage.py makemigrations
python manage.py migrate
```

## Best practices

Review generated migration files before committing. Do not casually delete migration history on shared projects.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
