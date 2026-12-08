# Python Virtual Environments

## Overview

Isolate dependencies per project so packages installed for one application do not affect another.

## Example

```python
python -m venv .venv
source .venv/bin/activate
python -m pip install django
python -m pip freeze > requirements.txt
```

## Best practices

Keep .venv out of version control. Recreate environments from requirements.txt and verify the installed framework version.

## Practice

- Implement the concept in a small Django learning project.
- Add a test or manual verification step.
- Document one common mistake and how to avoid it.
