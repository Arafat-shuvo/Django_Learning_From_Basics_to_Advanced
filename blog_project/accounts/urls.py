from django.urls import include, path

from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    # login, logout, password_change, password_reset ... from Django's built-in auth views
    path('', include('django.contrib.auth.urls')),
]
