# Django Deployment Fundamentals

A production Django deployment usually includes an application server, a reverse proxy or platform router, a database, static asset hosting, and environment configuration.

## Pre-deployment checklist

1. Set `DEBUG=False` and configure `ALLOWED_HOSTS`.
2. Load secrets from environment variables.
3. Configure a production database and apply migrations.
4. Configure static files and run `python manage.py collectstatic`.
5. Configure HTTPS and secure cookies.
6. Set up logging, backups, and monitoring.
7. Run tests and `python manage.py check --deploy`.

## WSGI and ASGI

WSGI is the traditional synchronous application interface. ASGI supports asynchronous applications and protocols. Choose an application server appropriate for the project and deployment platform.

The Django development server is for local development only. Follow the hosting provider's current deployment instructions for process management and networking.

## Practice

Prepare a deployment checklist for a small Django project and identify where each secret is stored.