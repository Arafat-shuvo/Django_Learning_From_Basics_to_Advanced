"""
04. Django Fundamentals
Create the app first:  python manage.py startapp blog
Add 'blog' to INSTALLED_APPS in settings.py.
"""

# ---------- blog/views.py ----------
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render


def home(request):
    return HttpResponse("Welcome to Django!")


def about(request):
    # Template rendering with context
    return render(request, "blog/about.html", {"title": "About Us"})


def post_detail(request, post_id):
    # Dynamic URL parameter
    return HttpResponse(f"Post number: {post_id}")


def info(request):
    # Request and Response objects
    data = {
        "method": request.method,
        "path": request.path,
        "query": request.GET.get("q", ""),
    }
    return JsonResponse(data)


# ---------- blog/urls.py ----------
from django.urls import path

urlpatterns = [
    path("", home, name="home"),
    path("about/", about, name="about"),
    path("post/<int:post_id>/", post_detail, name="post_detail"),
    path("info/", info, name="info"),
]

# ---------- mysite/urls.py ----------
# from django.urls import path, include
# urlpatterns = [path("", include("blog.urls"))]

# ---------- Template inheritance ----------
# templates/base.html:
#   <html><body>{% block content %}{% endblock %}</body></html>
# templates/blog/about.html:
#   {% extends "base.html" %}
#   {% block content %}<h1>{{ title }}</h1>{% endblock %}
#
# ---------- Static files ----------
# settings.py: STATIC_URL = "static/"
# template:    {% load static %}  <link rel="stylesheet" href="{% static 'css/style.css' %}">
