# Django REST Framework API Views

DRF provides class-based views for building HTTP APIs. `APIView` gives direct control over methods and responses.

```python
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class HealthView(APIView):
    def get(self, request):
        return Response({"status": "ok"}, status=status.HTTP_200_OK)
```

Map the class with `.as_view()` in URL configuration. Use serializers to validate request data and return consistent errors. Choose meaningful status codes such as 200, 201, 400, and 404.

## Generic views

For common model operations, consider `ListAPIView`, `RetrieveAPIView`, `CreateAPIView`, and related generic views instead of repeating boilerplate.

## Practice

Create a read-only list endpoint and a create endpoint with serializer validation.