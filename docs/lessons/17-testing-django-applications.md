# Testing Django Applications

## Overview

Tests verify observable behavior, including success paths, invalid input, and permission boundaries.

## Example

```python
class HomeTests(TestCase):
    def test_home(self):
        response = self.client.get(reverse('pages:home'))
        self.assertEqual(response.status_code, 200)

python manage.py test
```

## Best practices

Keep tests independent and deterministic. Test models, forms, views, and APIs as the project grows.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
