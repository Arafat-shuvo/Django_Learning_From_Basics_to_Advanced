"""
09. Advanced Django
Covers: CBV vs FBV, middleware, signals, pagination, search, messages,
custom template tags, error handling.
"""
import time

from django import template
from django.contrib import messages
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import Q
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView

from .models import Post


# ---------- Function-Based View with pagination, search, messages ----------
def post_list_fbv(request):
    query = request.GET.get("q", "")
    posts = Post.objects.all().order_by("-created_at")
    if query:
        posts = posts.filter(Q(title__icontains=query) | Q(content__icontains=query))
    paginator = Paginator(posts, 5)
    page_obj = paginator.get_page(request.GET.get("page"))
    messages.info(request, f"{paginator.count} post(s) found")
    return render(request, "blog/post_list.html", {"page_obj": page_obj, "q": query})


# ---------- Class-Based Views ----------
class PostListView(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"
    paginate_by = 5


class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post_detail.html"


# ---------- Middleware (add path to MIDDLEWARE in settings.py) ----------
class TimingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = time.time()
        response = self.get_response(request)
        response["X-Process-Time"] = f"{time.time() - start:.4f}s"
        return response


# ---------- Signals ----------
@receiver(post_save, sender=User)
def user_created(sender, instance, created, **kwargs):
    if created:
        print(f"New user created: {instance.username}")


# ---------- Custom template tag (blog/templatetags/blog_tags.py) ----------
register = template.Library()


@register.simple_tag
def total_posts():
    return Post.objects.count()

# usage in a template:  {% load blog_tags %}  {% total_posts %}


# ---------- Error handling ----------
# mysite/urls.py:
#   handler404 = "blog.views.custom_404"
# blog/views.py:
#   def custom_404(request, exception):
#       return render(request, "404.html", status=404)
