# Templates and Static Files

Templates separate presentation from Python view logic.

## Template directories

A common app layout is:

```text
blog/
  templates/
    blog/
      base.html
      index.html
  static/
    blog/
      style.css
```

## Template inheritance

`base.html`:

```html
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>{% block title %}Learning{% endblock %}</title></head>
<body>
  <main>{% block content %}{% endblock %}</main>
</body>
</html>
```

`index.html`:

```html
{% extends "blog/base.html" %}
{% block title %}Home{% endblock %}
{% block content %}<h1>{{ heading }}</h1>{% endblock %}
```

## Static assets

Load static files with the built-in tag:

```django
{% load static %}
<link rel="stylesheet" href="{% static 'blog/style.css' %}">
```

During deployment, configure static storage and run `python manage.py collectstatic`. Do not use the development static-file behavior as a production strategy.

## Practice

Create a base template, extend it in two pages, and attach a stylesheet.