# Class-Based Views

Class-based views organize request handling into reusable classes. Django includes generic views for common patterns.

## Example: list view

```python
from django.views.generic import ListView
from .models import Article

class ArticleListView(ListView):
    model = Article
    template_name = "blog/article_list.html"
    context_object_name = "articles"
    paginate_by = 10
```

Connect the view in `urls.py`:

```python
path("articles/", ArticleListView.as_view(), name="article-list")
```

## Common generic views

- `TemplateView`: render a template.
- `ListView`: display a collection.
- `DetailView`: display one object.
- `CreateView`: create an object.
- `UpdateView`: edit an object.
- `DeleteView`: delete an object after confirmation.

Use `LoginRequiredMixin` and permission checks where needed. Override `get_queryset()` to scope data to the current user when appropriate.

## Practice

Build a list/detail pair and add pagination.