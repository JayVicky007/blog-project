# Filmshift Blog

Filmshift is a Django blog application with user registration and login, categorized posts, image uploads, search, comments, likes, and contact messages.

## Features

- User registration, login, and logout
- Create, edit, and delete blog posts
- Categories and category filtering
- Post search and author pages
- Comments and post likes
- Image uploads
- Django admin interface
- SQLite database for local development

## Requirements

- Python 3.10 or newer
- Windows PowerShell or Command Prompt
- Internet access for installing Python packages

## Quick start on Windows

Open PowerShell in the project directory.

### Option 1: Use the existing virtual environment

```powershell
.\.venv312\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

If PowerShell blocks activation, run this once in your current PowerShell session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv312\Scripts\Activate.ps1
```

Alternatively, activate the environment from Command Prompt:

```bat
.venv312\Scripts\activate.bat
```

Deactivate it with:

```powershell
deactivate
```

### Option 2: Create a fresh virtual environment

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

The existing `.venv312` is already tied to Python 3.12 and may contain Windows-specific packages. A new `.venv` is more portable and does not depend on the existing environment.

## Environment variables

Create or update `.env` in the project root:

```dotenv
SECRET_KEY=django-insecure-local-development-key-change-before-production
DATABASE_URL=sqlite:///db.sqlite3
```

Do not commit `.env` or production secrets. The `.env` file is ignored by Git.

For PostgreSQL, set `DATABASE_URL` to a valid database URL, for example:

```dotenv
DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/DATABASE_NAME
```

## Database and admin

Apply migrations:

```powershell
python manage.py migrate
```

Create an administrator account:

```powershell
python manage.py createsuperuser
```

Then open:

- Application: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## Useful commands

```powershell
python manage.py runserver
python manage.py makemigrations
python manage.py migrate
python manage.py test
python manage.py collectstatic
```

## Project structure

```text
filmapp/       Django application, models, views, forms, templates, and tests
filmshift/     Project settings and URL configuration
media/         Uploaded media files
staticfiles/   Collected static files
templates/     HTML templates, as organized by the Django app
requirements.txt
Pipfile
Pipfile.lock
manage.py
```

## Troubleshooting virtual environments

- Confirm the prompt shows `(.venv)` or `(.venv312)` after activation.
- Confirm VS Code selected the environment interpreter:
  `Ctrl+Shift+P` -> `Python: Select Interpreter` -> choose `.venv\Scripts\python.exe` or `.venv312\Scripts\python.exe`.
- Run `where python` to check that `python` resolves to the virtual environment before running Django commands.
- Virtual environments must not be moved or copied between machines. Create a fresh environment and install from `requirements.txt` on the other machine.
- If a newly cloned environment is missing packages, run `python -m pip install -r requirements.txt`.
