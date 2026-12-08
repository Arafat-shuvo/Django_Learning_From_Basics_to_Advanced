# Authentication

## Overview

Django provides password hashing, sessions, authentication backends, and reusable authentication views.

## Example

```python
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    ...
```

## Best practices

Prefer built-in authentication components. If a custom user model is needed, set AUTH_USER_MODEL before initial migrations.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
