# Django Project and App Structure

A **project** contains site-wide configuration. An **app** contains a focused feature, such as a blog, accounts, or inventory.

## Create an app

```bash
python manage.py startapp blog
```

Register it in `INSTALLED_APPS` in the project settings:

```python
INSTALLED_APPS = [
    # Django built-in apps...
    "blog",
]
```

## Important files

- `manage.py`: command-line utility for administrative tasks.
- `settings.py`: installed apps, middleware, database, templates, and security settings.
- `urls.py`: top-level URL routing.
- `asgi.py` / `wsgi.py`: application entry points for deployment.
- `models.py`: database models.
- `views.py`: request handling and response logic.
- `admin.py`: admin-site registration and customization.
- `apps.py`: application configuration.
- `tests.py`: automated tests.

## Keep apps focused

Prefer small apps with clear responsibilities. Include app URLs in the project URL configuration with `include()` as the project grows.

## Practice

Create `blog` and `accounts` apps and explain which feature belongs in each.