# Environment Variables and Secrets

## Overview

Production credentials and secret keys must not be committed to source control.

## Example

```python
import os
SECRET_KEY = os.environ['DJANGO_SECRET_KEY']
DEBUG = os.environ.get('DJANGO_DEBUG', 'false').lower() == 'true'
```

## Best practices

Ignore local .env files. Use DEBUG=False, configure ALLOWED_HOSTS, enforce HTTPS, and rotate any exposed secret.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
