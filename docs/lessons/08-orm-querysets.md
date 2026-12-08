# ORM QuerySets

## Overview

QuerySets provide a composable, lazy interface for database reads.

## Example

```python
Article.objects.filter(title__icontains='django')
Article.objects.order_by('-created_at')
```

## Best practices

Use get() only when one result is expected. Consider select_related() for single-valued relations and prefetch_related() for collections.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
