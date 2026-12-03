# NetPulse Django

NetPulse is an independent Django MTV network-device monitoring application.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 127.0.0.1:8085
```

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create an interactive admin account; never commit credentials:

```bash
python manage.py createsuperuser
```

Admin: http://127.0.0.1:8085/admin/

Dashboard: http://127.0.0.1:8085/

Inventory: http://127.0.0.1:8085/devices/

## Django ORM

```bash
python manage.py shell
```

Examples:

```python
Device.objects.all()
Device.objects.count()
Device.objects.filter(status='Online')
Device.objects.filter(device_type='Router')
Device.objects.filter(location='Chennai')
Device.objects.filter(device_name__icontains='Core')
```

`all()` and `filter()` map to SQL `SELECT` queries. `count()` returns the row count in SQL.

## Migrations

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py makemigrations --check --dry-run
python manage.py showmigrations devices
python manage.py check
python manage.py test
```

## Seed data

```bash
python manage.py seed_devices
python manage.py seed_devices
```

The command is idempotent and uses `get_or_create(device_id=..., defaults=...)`. It creates 15 predefined devices on a fresh database: 5 Router, 5 Switch, 5 Server; 11 Online and 4 Offline; 5 locations. Existing learner records are never overwritten or deleted. The second run inserts 0 records.

## MTV request flow

Browser -> URL configuration -> Django view -> Device model/ORM -> SQLite -> template -> browser.

## Screenshot checklist

- Django Admin Devices page showing list, Add and Change controls
- Dashboard at `/` showing 15 / 11 / 4 / 5 for a fresh database
- Inventory search result
- Status/type filter result
- Add Device link opening Django Admin

# django1
