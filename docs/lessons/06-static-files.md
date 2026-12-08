# Static Files

## Overview

Static assets include CSS, JavaScript, and logos. App-specific static directories help prevent filename collisions.

## Example

```python
STATIC_URL = 'static/'

{% load static %}
<link rel='stylesheet' href="{% static 'pages/site.css' %}">
```

## Best practices

Use collectstatic for deployment and configure a production web server or storage backend to serve collected files.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
