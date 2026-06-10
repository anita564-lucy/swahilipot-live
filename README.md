# Swahilipot Live

Live radio player + Host Q&A dashboard for Swahilipot FM.

## Setup locally

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Admin login (dev)
URL: http://localhost:8000/admin/
Username: admin
Password: admin1234

## Features
- Live radio stream player (91.7, 91.9, 91.5 FM)
- Auto-rotating slideshow of all shows
- Show detail pages
- Host Q&A dashboard — launch questions, log callers/texters, track history

## Deploy to Render
1. Push to GitHub
2. New Web Service on Render
3. Build command: `pip install -r requirements.txt && python manage.py migrate`
4. Start command: `gunicorn swahilipot_live.wsgi`
5. Add env vars: SECRET_KEY, DEBUG=False
