# DRF ViewSets and Routers

ViewSets group related API actions such as listing, retrieving, creating, updating, and deleting records.

```python
from rest_framework.viewsets import ModelViewSet
from .models import Article
from .serializers import ArticleSerializer

class ArticleViewSet(ModelViewSet):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer
```

Register the viewset with a router:

```python
from rest_framework.routers import DefaultRouter
from .views import ArticleViewSet

router = DefaultRouter()
router.register("articles", ArticleViewSet, basename="article")
urlpatterns = router.urls
```

Always scope querysets and permissions appropriately. A default `ModelViewSet` exposes write actions, so use read-only viewsets or explicit permissions when edits are not allowed.

## Practice

Register a read-only endpoint and add a custom `@action` for a domain-specific operation.