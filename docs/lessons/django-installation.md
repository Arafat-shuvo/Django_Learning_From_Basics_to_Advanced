# Install Django

## 1. Check Python

```bash
python3 --version
```

Use a currently supported Python release compatible with the Django version selected for the project.

## 2. Create a virtual environment

```bash
mkdir django-learning
cd django-learning
python3 -m venv .venv
source .venv/bin/activate  # Linux/macOS
# .venv\\Scripts\\activate  # Windows PowerShell
```

## 3. Install Django

```bash
python -m pip install --upgrade pip
python -m pip install Django
python -m django --version
```

## 4. Start a project

```bash
django-admin startproject config .
python manage.py runserver
```

Open the local development address printed by the server. Stop it with `Ctrl+C`.

## Troubleshooting

- If `django-admin` is not found, confirm the virtual environment is active and use `python -m django`.
- If the port is busy, run `python manage.py runserver 8001`.
- Do not use the development server as a production server.

## Practice

Create a second virtual environment, install Django, and record the installed version.