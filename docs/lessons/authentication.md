# Django Authentication

Django includes a user authentication system with password hashing, sessions, and permission support.

## Registration

For a basic registration flow, use `UserCreationForm` or a carefully designed custom form. Validate input on the server and never store raw passwords.

## Login and logout

Django provides `LoginView` and `LogoutView`. Configure URL patterns and templates rather than implementing password checking manually.

```python
from django.contrib.auth import views as auth_views
from django.urls import path

urlpatterns = [
    path("login/", auth_views.LoginView.as_view(), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]
```

Use `@login_required` for function-based views or `LoginRequiredMixin` for class-based views. Check permissions on the server for every protected operation.

## Security reminders

- Keep CSRF protection enabled.
- Use HTTPS in production.
- Use Django's password validators.
- Do not expose private account data in templates or API responses.

## Practice

Create a protected dashboard and test anonymous and authenticated access.