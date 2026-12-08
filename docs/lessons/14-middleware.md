# Middleware

## Overview

Middleware components inspect or modify requests and responses in a configured chain.

## Example

```python
class HeaderMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    def __call__(self, request):
        response = self.get_response(request)
        response['X-App'] = 'LearningDemo'
        return response
```

## Best practices

Middleware order matters. Keep middleware small and use Django's established security middleware for security-sensitive behavior.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
