# URL Routing and Views

Django maps an incoming URL to a view. The view receives an `HttpRequest` and returns an `HttpResponse`.

## App URL configuration

Create `blog/urls.py`:

```python
from django.urls import path
from . import views

app_name = "blog"
urlpatterns = [
    path("", views.index, name="index"),
    path("posts/<int:post_id>/", views.detail, name="detail"),
]
```

Include it from the project URL configuration:

```python
from django.urls import include, path

urlpatterns = [path("blog/", include("blog.urls"))]
```

## Function-based view

```python
from django.http import HttpResponse

def index(request):
    return HttpResponse("Welcome to the blog")
```

For HTML templates, use `render(request, "blog/index.html", context)`. Use named URLs and `{% url 'blog:index' %}` instead of hard-coding paths.

## Practice

1. Add a detail route using an integer parameter.
2. Return a 404 for a missing object with `get_object_or_404`.
3. Add a namespaced URL and reverse it in a template.