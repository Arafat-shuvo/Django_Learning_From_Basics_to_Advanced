"""
10. Django REST Framework
Install:  pip install djangorestframework
settings.py: add 'rest_framework' to INSTALLED_APPS
"""
from rest_framework import serializers, viewsets, permissions
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.routers import DefaultRouter

from .models import Post


# ---------- Serializer ----------
class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ["id", "title", "content", "published", "created_at", "category"]


# ---------- Simple API view ----------
@api_view(["GET", "POST"])
def post_list_api(request):
    if request.method == "GET":
        return Response(PostSerializer(Post.objects.all(), many=True).data)
    serializer = PostSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)


# ---------- ViewSet gives full CRUD ----------
class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all().order_by("-created_at")
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


router = DefaultRouter()
router.register(r"posts", PostViewSet, basename="post")
# mysite/urls.py:  path("api/", include(router.urls))

# ---------- API authentication (settings.py) ----------
# REST_FRAMEWORK = {
#     "DEFAULT_AUTHENTICATION_CLASSES": [
#         "rest_framework.authentication.SessionAuthentication",
#         "rest_framework.authentication.TokenAuthentication",
#     ],
# }
# add 'rest_framework.authtoken' to INSTALLED_APPS, then run migrate

# ---------- API testing ----------
# curl http://127.0.0.1:8000/api/posts/
# curl -X POST http://127.0.0.1:8000/api/posts/ -H "Authorization: Token <token>" \
#      -H "Content-Type: application/json" -d '{"title":"Hi","content":"Body","category":1}'
