# Function-Based Views

## Overview

A view accepts an HttpRequest and returns an HttpResponse. Use render() for template responses.

## Example

```python
from django.shortcuts import render

def home(request):
    return render(request, 'pages/home.html', {'heading': 'Welcome'})
```

## Best practices

Keep views focused on HTTP coordination. Put complex reusable business rules in separate functions or services.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
