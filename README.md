# Event Registration System

A Django-based event registration system with form validation.

## Project Structure

```
event_project/
├── manage.py
├── requirements.txt
├── event_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── events/                          # Part 1: Django App
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py                    # Part 2: EventRegistration model
    ├── forms.py                     # Part 3 & 4: ModelForm + validation
    ├── views.py                     # Part 5: View
    ├── urls.py
    ├── migrations/
    │   ├── __init__.py
    │   └── 0001_initial.py
    └── templates/
        └── events/
            ├── register.html        # Part 6: Template
            └── success.html
```

## Validation Rules

| Field      | Rule                                  |
|------------|---------------------------------------|
| full_name  | At least 5 characters                 |
| email      | Must end with `@gmail.com`            |
| age        | Must be 18 or above                   |
| password   | At least 8 characters                 |

---

## Local Setup

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/event-registration.git
cd event-registration

# 2. Create and activate virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run migrations
python manage.py migrate

# 5. Start the development server
python manage.py runserver
```

Visit: http://127.0.0.1:8000/

---

## Deploying to PythonAnywhere

1. **Sign up** at https://www.pythonanywhere.com (free Beginner account works)

2. **Open a Bash console** and run:
   ```bash
   git clone https://github.com/YOUR_USERNAME/event-registration.git
   cd event-registration
   pip3.10 install --user django
   python manage.py migrate
   ```

3. **Create a Web App:**
   - Dashboard → Web → Add a new web app
   - Choose **Manual configuration** → Python 3.10
   - Set **Source code**: `/home/YOUR_PA_USERNAME/event-registration`
   - Set **Working directory**: `/home/YOUR_PA_USERNAME/event-registration`

4. **Edit the WSGI file** (link shown on the Web tab):
   ```python
   import os, sys
   path = '/home/YOUR_PA_USERNAME/event-registration'
   if path not in sys.path:
       sys.path.insert(0, path)
   os.environ['DJANGO_SETTINGS_MODULE'] = 'event_project.settings'
   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```

5. **Add your domain to ALLOWED_HOSTS** in `settings.py`:
   ```python
   ALLOWED_HOSTS = ['YOUR_PA_USERNAME.pythonanywhere.com']
   ```

6. Click **Reload** on the Web tab.

Visit: `https://YOUR_PA_USERNAME.pythonanywhere.com`
