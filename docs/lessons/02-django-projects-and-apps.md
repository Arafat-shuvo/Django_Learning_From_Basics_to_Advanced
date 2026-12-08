# Django Projects and Apps

## Overview

A project contains site-wide configuration; an app owns a focused feature such as pages, blog, or accounts.

## Example

```python
django-admin startproject config .
python manage.py startapp pages
```

## Best practices

Add the app to INSTALLED_APPS. Keep each app cohesive and avoid placing every feature in one oversized app.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
