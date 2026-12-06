# Fieldwork Design Day — Django event registration

A Django-based event registration site with a responsive landing page, registration form, confirmation page, and SQLite-backed admin listing.

## Run locally (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations events
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

If PowerShell prevents environment activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate again.

Open `http://127.0.0.1:8000/` for the event site and `http://127.0.0.1:8000/admin/` to manage registrations.

The event details shown on the pages are sample content. Change the templates to use the real event date, time, and location before publishing. The included secret key and development settings are for local use only; configure secure settings and a private secret key before deployment.
