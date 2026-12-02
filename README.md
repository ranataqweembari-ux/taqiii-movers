# TAQIII MOVERS — Enterprise Bus Company Management System

Complete, production-ready Python & Django fleet, route, terminal, driver, scheduling, seat layout, and reporting management platform.

## Quick Start (Windows PowerShell / CMD)

```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python manage.py makemigrations core accounts companies fleet terminals routes drivers scheduling reports
python manage.py migrate
python manage.py seed_taqiii
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

