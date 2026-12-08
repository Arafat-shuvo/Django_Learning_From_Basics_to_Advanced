# Environment Variables and Secrets

Do not commit production credentials or secret keys to Git. Load configuration from environment variables.

## Example settings

```python
import os

SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]
DEBUG = os.environ.get("DJANGO_DEBUG", "false").lower() == "true"
ALLOWED_HOSTS = os.environ.get("DJANGO_ALLOWED_HOSTS", "localhost").split(",")
```

## Local development

Create a local `.env` file only if your chosen tooling loads it, and add it to `.gitignore`. Commit a `.env.example` containing placeholder values, never real secrets.

## Good practices

- Use a secret manager or deployment platform environment settings in production.
- Rotate credentials if they are accidentally exposed.
- Validate required variables at startup.
- Keep development and production settings distinct.

## Practice

Move a local database password out of settings and confirm that `.env` is not tracked by Git.