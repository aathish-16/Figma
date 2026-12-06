# Ex08 — Event Registration Web Application

Design and develop an event registration website inspired by the Figma design. The Django app provides an event landing page, registration form, confirmation screen, SQLite persistence, and an admin listing of participants.

## Figma design process

1. Use frames to represent the home, registration, and confirmation screens.
2. Add column grids for consistent spacing and alignment.
3. Add shapes, text, buttons, and icons.
4. Use Auto Layout for flexible, responsive designs.
5. Define reusable color, text, and effect styles.
6. Name layers logically and group related elements.
7. Link frames to represent navigation and interactions.

## Run locally (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

If PowerShell prevents environment activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate again.

Open `http://127.0.0.1:8000/` for the event site and `http://127.0.0.1:8000/admin/` to manage registrations.

The displayed event date and location are sample content; update the templates with the real event details before use. The included Django settings are for local development only. Configure a private secret key and secure production settings before deployment.
