# Testing Django Applications

Automated tests protect behavior as an application evolves. Django's `TestCase` provides database isolation for many model and view tests.

## Example

```python
from django.test import TestCase
from django.urls import reverse

class HomePageTests(TestCase):
    def test_home_page_returns_success(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
```

Run tests with:

```bash
python manage.py test
```

Test models, forms, permissions, redirects, and API responses. Include both valid and invalid inputs. Avoid relying on production data or external services in unit tests; mock network boundaries where appropriate.

## Practice

Add tests for a form's invalid input and for an anonymous user accessing a protected view.