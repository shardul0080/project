Setup
1. Create virtualenv and install:

```bash
python -m venv .venv
.
# Windows
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Run migrations and create superuser:

```bash
python manage.py migrate
python manage.py createsuperuser
```

3. Run development server:

```bash
python manage.py runserver
```

Usage
- Admin: `http://127.0.0.1:8000/admin/` — create users and `UserProfile`s.
- Frontend dashboard: `http://127.0.0.1:8000/` — shows Leaflet map and analytics summary.

API Endpoints
- `POST /api/events/` — log an event (requires authentication). Fields: `event_type` ("login" or "button_click"), `button_name` (required for button_click).
- `GET /api/analytics/summary/` — aggregated counts.
- `GET /api/analytics/buttons/` — total clicks per button.

Notes : 
- The API uses Basic + Session auth for `POST /api/events/`. For the frontend demo, log into the admin first to create an authenticated session.


admin name => admin
password => adminpass
admin pannel => http://127.0.0.1:8000/admin/ 
main dashbord => http://127.0.0.1:8000/

