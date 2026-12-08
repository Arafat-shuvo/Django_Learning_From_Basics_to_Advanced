"""
08. Authentication and Authorization
Files: accounts/views.py and accounts/urls.py
"""
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Group, Permission
from django.shortcuts import render, redirect


# ---------- User registration ----------
def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Account created. Please log in.")
        return redirect("login")
    return render(request, "accounts/register.html", {"form": form})


# ---------- Login and logout ----------
def user_login(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST["username"],
            password=request.POST["password"],
        )
        if user is not None:
            login(request, user)  # creates the session
            return redirect("dashboard")
        messages.error(request, "Invalid username or password.")
    return render(request, "accounts/login.html")


def user_logout(request):
    logout(request)  # clears the session
    return redirect("login")


# ---------- Authorization ----------
@login_required(login_url="login")
def dashboard(request):
    return render(request, "accounts/dashboard.html")


@permission_required("blog.add_post", raise_exception=True)
def add_post_page(request):
    return render(request, "blog/post_form.html")


# ---------- Groups and roles (e.g. in a shell or data migration) ----------
# editors = Group.objects.create(name="Editors")
# editors.permissions.add(Permission.objects.get(codename="add_post"))
# user.groups.add(editors)

# ---------- Password management (urls.py) ----------
# from django.contrib.auth import views as auth_views
# path("password-change/", auth_views.PasswordChangeView.as_view(), name="password_change"),
# path("password-reset/", auth_views.PasswordResetView.as_view(), name="password_reset"),

# ---------- Session management ----------
# request.session["visits"] = request.session.get("visits", 0) + 1
# settings.py: SESSION_COOKIE_AGE = 1209600  (2 weeks)
