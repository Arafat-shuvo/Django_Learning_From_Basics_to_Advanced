"""
06. Django Forms
Files: blog/forms.py and blog/views.py
"""
from django import forms
from django.shortcuts import render, redirect

from .models import Post


# ---------- Normal Django Form ----------
class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)

    # Form validation
    def clean_message(self):
        message = self.cleaned_data["message"]
        if len(message) < 10:
            raise forms.ValidationError("Message must be at least 10 characters.")
        return message


# ---------- ModelForm ----------
class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "content", "category", "published"]


# ---------- Handling POST requests ----------
def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            return redirect("home")
    else:
        form = ContactForm()
    return render(request, "blog/contact.html", {"form": form})


def create_post(request):
    form = PostForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("home")
    return render(request, "blog/post_form.html", {"form": form})


# ---------- File and image uploads ----------
# models.py:  image = models.ImageField(upload_to="posts/", blank=True)   (needs: pip install pillow)
# settings.py: MEDIA_URL = "/media/"; MEDIA_ROOT = BASE_DIR / "media"
# template:   <form method="post" enctype="multipart/form-data">{% csrf_token %}{{ form.as_p }}</form>
# view:       form = PostForm(request.POST, request.FILES)
