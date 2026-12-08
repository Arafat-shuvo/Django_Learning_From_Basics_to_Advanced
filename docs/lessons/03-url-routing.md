# URL Routing

## Overview

URL patterns map request paths to views. Named routes make links resilient when paths change.

## Example

```python
from django.urls import path
from . import views

app_name = 'pages'
urlpatterns = [path('', views.home, name='home')]
```

## Best practices

Include app URLs from the project URLconf. Use {% url 'pages:home' %} in templates and reverse() in Python.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
