# Django Admin Customization

The Django admin provides a trusted staff interface for managing model records.

## Register a model

```python
from django.contrib import admin
from .models import Article

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at")
    search_fields = ("title", "body")
    list_filter = ("created_at",)
    ordering = ("-created_at",)
```

Create an administrator account with:

```bash
python manage.py createsuperuser
```

Run the development server and visit `/admin/`. Only trusted staff should receive admin access.

## Useful options

- `list_display`: columns in the change list.
- `search_fields`: searchable text fields.
- `list_filter`: sidebar filters.
- `readonly_fields`: values that staff cannot edit.
- `fieldsets`: organize the edit form.

## Practice

Register a second model, add a filter, and restrict a field to read-only.