# Template Inheritance

## Overview

A base template provides shared layout while child templates fill named blocks.

## Example

```python
{% extends 'base.html' %}
{% block title %}About{% endblock %}
{% block content %}<h1>About</h1>{% endblock %}
```

## Best practices

Use include for reusable fragments. Keep autoescaping enabled and never mark untrusted user content safe.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
