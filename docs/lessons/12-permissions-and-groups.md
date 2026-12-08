# Permissions and Groups

## Overview

Authentication identifies a user; authorization decides which operations and records that user may access.

## Example

```python
if request.user.has_perm('articles.change_article'):
    ...
```

## Best practices

Check object ownership on every protected operation. Hiding a button in a template is not an authorization control.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
