"""
07. Django Admin Panel
File location: blog/admin.py

Create a superuser:
    python manage.py createsuperuser
Then open http://127.0.0.1:8000/admin/
"""
from django.contrib import admin

from .models import Category, Post


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # Customizing the admin interface
    list_display = ("title", "category", "published", "created_at")
    list_filter = ("published", "category", "created_at")
    search_fields = ("title", "content")
    list_editable = ("published",)
    ordering = ("-created_at",)
    date_hierarchy = "created_at"
