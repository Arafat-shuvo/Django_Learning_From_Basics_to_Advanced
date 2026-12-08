# Django REST Framework Serializers

Serializers convert complex objects to native Python data types and validate incoming data.

## ModelSerializer example

```python
from rest_framework import serializers
from .models import Article

class ArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = ["id", "title", "body", "created_at"]
        read_only_fields = ["id", "created_at"]
```

## Validate input

```python
serializer = ArticleSerializer(data=request.data)
if serializer.is_valid():
    article = serializer.save()
else:
    return Response(serializer.errors, status=400)
```

Use field-level `validate_<field>()` methods for one field and `validate()` for cross-field rules. Always choose fields explicitly; do not expose internal or sensitive model fields by default.

## Practice

Add a maximum title length rule, a cross-field validation rule, and serializer tests.