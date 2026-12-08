# DRF ViewSets and Routers

## Overview

ViewSets group common API actions and routers generate URL patterns for them.

## Example

```python
class ArticleViewSet(ModelViewSet):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer

router.register('articles', ArticleViewSet)
```

## Best practices

Apply permissions and scope querysets to authorized data. Do not expose private records through unrestricted querysets.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
