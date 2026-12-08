# Django Forms and Validation

Django forms validate incoming data and provide a consistent way to render fields and errors.

## Define a form

```python
from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)
```

## Handle a POST request

```python
def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data["name"]
            # Process validated data here.
    else:
        form = ContactForm()
    return render(request, "contact.html", {"form": form})
```

In the template, render `{{ form }}` or each field and its errors. Include `{% csrf_token %}` inside POST forms. Never trust client-side validation alone.

## ModelForm

Use `forms.ModelForm` when a form maps to a model. Explicitly select allowed fields with `fields` to avoid exposing sensitive model attributes.

## Practice

Add a custom validator, show field errors, and write a test for invalid input.