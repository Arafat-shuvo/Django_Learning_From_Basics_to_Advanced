# Django Security Checklist

Use this checklist before deploying a Django application.

- Set `DEBUG = False` in production.
- Keep `SECRET_KEY` outside source control and load it from the environment.
- Configure `ALLOWED_HOSTS` with the intended hostnames.
- Serve the site over HTTPS and enable secure session and CSRF cookies.
- Keep CSRF middleware enabled for browser-based forms.
- Validate all user input on the server.
- Use Django ORM parameterization; avoid constructing raw SQL with string interpolation.
- Escape untrusted content in templates; do not mark user content as safe.
- Restrict admin and staff access using least privilege.
- Keep Django and dependencies patched.
- Review uploaded files and enforce size/type limits.
- Configure logging without recording passwords, tokens, or sensitive personal data.

## Verify deployment settings

```bash
python manage.py check --deploy
```

Review every warning in the context of the deployment environment. This command is a useful check, not a substitute for a security review.

## Practice

Run the deployment check and document how each relevant warning is addressed.