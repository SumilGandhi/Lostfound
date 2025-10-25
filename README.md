# Lost & Found (Django)

This is a minimal Lost & Found Django project (starter) that supports:

- Students reporting lost/found items (with image, location, date)
- Faculty/Admin can verify and mark items as resolved
- Basic email notifications via console backend (configure SMTP for real emails)

Setup (Windows PowerShell):

```powershell
cd C:\Users\venka\OneDrive\Desktop\Lostfound
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Notes:
- Media uploads are saved to the `media/` folder.
- To send real emails, set env var `DJANGO_EMAIL_BACKEND=smtp` and provide `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`.
