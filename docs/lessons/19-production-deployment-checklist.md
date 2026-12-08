# Production Deployment Checklist

## Overview

A deployment needs secure settings, a production server, static asset handling, monitoring, and backups.

## Example

```python
python manage.py check --deploy
python manage.py collectstatic
# Apply migrations as a controlled deployment step
```

## Best practices

Do not use runserver in production. Test backup restoration and document rollback procedures.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
