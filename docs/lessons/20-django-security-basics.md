# Django Security Basics

## Overview

Django provides useful protections, but application code and deployment configuration still matter.

## Example

```python
# Keep CSRF middleware enabled
# Use ORM queries instead of concatenating SQL
# Validate uploaded files and enforce authorization
```

## Best practices

Keep template autoescaping enabled, patch dependencies, use HTTPS and secure cookies, and never expose debug tracebacks in production.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
