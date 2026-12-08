# PostgreSQL with Django

SQLite is convenient for learning. PostgreSQL is a robust relational database commonly used in production.

## Install a PostgreSQL driver

Choose a driver version compatible with your Python and Django environment, then install it in the active virtual environment. Consult the driver's current installation documentation.

## Configure the database

A settings example using environment variables:

```python
import os

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ["POSTGRES_DB"],
        "USER": os.environ["POSTGRES_USER"],
        "PASSWORD": os.environ["POSTGRES_PASSWORD"],
        "HOST": os.environ.get("POSTGRES_HOST", "localhost"),
        "PORT": os.environ.get("POSTGRES_PORT", "5432"),
    }
}
```

Never commit real database credentials. After configuring a database, run migrations and verify connectivity with a simple management command or application test.

## Practice

Configure a local development database and document the environment variables required to connect.