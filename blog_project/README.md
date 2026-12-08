# Django Blog Project

A complete, working blog built with Django. It puts the roadmap topics together in one project:
models, ORM, class-based views, templates with inheritance, forms (ModelForm), admin panel,
authentication (register / login / logout), permissions (only the author can edit or delete),
pagination, search, messages framework and unit tests.

## Setup

```bash
cd blog_project
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux / macOS
pip install -r requirements.txt

python manage.py makemigrations blog
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the blog and http://127.0.0.1:8000/admin/ for the admin panel.

## Run tests

```bash
python manage.py test
```

## Features

| Feature | Where |
|---|---|
| Models (Category, Post) | `blog/models.py` |
| Class-based views, search, pagination | `blog/views.py` |
| ModelForm | `blog/forms.py` |
| Admin customization | `blog/admin.py` |
| Register / login / logout | `accounts/`, `templates/registration/` |
| Template inheritance | `templates/base.html` |
| Tests | `blog/tests.py` |

## Environment variables (production)

- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG` (`True` or `False`)
- `ALLOWED_HOSTS` (comma separated)
