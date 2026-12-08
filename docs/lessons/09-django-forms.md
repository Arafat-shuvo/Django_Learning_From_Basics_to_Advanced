# Django Forms

## Overview

Forms parse and validate submitted input on the server and provide structured error reporting.

## Example

```python
class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
```

## Best practices

Bind request.POST, call is_valid(), and use cleaned_data. Include csrf_token in state-changing HTML forms.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
