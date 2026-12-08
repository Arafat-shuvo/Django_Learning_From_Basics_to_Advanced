# Admin Customization

## Overview

The admin is a staff interface for trusted data management, not a replacement for a public user interface.

## Example

```python
@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title',)
```

## Best practices

Grant staff access carefully and use model permissions to limit what each role can do.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
