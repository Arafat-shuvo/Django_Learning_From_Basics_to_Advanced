# Middleware and Signals

## Middleware

Middleware is a request/response hook that runs around view processing. It is configured in `MIDDLEWARE` and order matters.

A simplified custom middleware:

```python
class RequestTimingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        return response
```

Register it using its dotted Python path. Keep middleware focused and avoid expensive work on every request.

## Signals

Signals allow decoupled receivers to react to events such as model saves. Use them sparingly because hidden side effects can make code harder to follow.

```python
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Article

@receiver(post_save, sender=Article)
def article_saved(sender, instance, created, **kwargs):
    if created:
        print("A new article was created")
```

Place receiver registration in an app config's `ready()` method when needed.

## Practice

Write a small middleware and test that a receiver is called after a model save.