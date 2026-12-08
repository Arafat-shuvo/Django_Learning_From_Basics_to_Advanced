# 03. Introduction to Django

Django is a high-level Python web framework that follows the MVT (Model-View-Template) pattern.

## Installation and Setup

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux / macOS
pip install django
django-admin --version
```

## Create a Project

```bash
django-admin startproject mysite
cd mysite
python manage.py runserver
```

Open http://127.0.0.1:8000/ in the browser.

## Project Structure

```
mysite/
    manage.py          # command-line utility
    mysite/
        __init__.py
        settings.py    # project settings
        urls.py        # root URL configuration
        asgi.py
        wsgi.py
```
