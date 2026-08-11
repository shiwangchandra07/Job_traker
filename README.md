# Job/Internship Application Tracker

A Django-based web application to manage job and internship applications with secure
user authentication, CRUD operations, status tracking, and search/filter functionality.
Built using Django ORM, Django Forms, and session-based authentication for an
efficient and user-friendly application management system.

## Features
- User registration and login (session-based authentication)
- Add, view, edit, and delete job/internship applications (full CRUD)
- Track status: Applied, Shortlisted, Interview Scheduled, Offer Received, Rejected, Withdrawn
- Search by company, role, or location
- Filter by status and application type (Job / Internship)
- Dashboard with quick stats (total, applied, interview, offers, rejected)
- Per-user data isolation — each user only sees their own applications
- Django admin panel support

## Tech Stack
- Backend: Django (Python)
- Database: SQLite (default, easy to switch to PostgreSQL/MySQL)
- Frontend: Django Templates + custom CSS
- Auth: Django's built-in session-based authentication system

## Project Structure
```
job_tracker/
├── job_tracker/          # Project settings, URLs, WSGI/ASGI
├── tracker/               # Main app
│   ├── models.py          # Application model
│   ├── forms.py           # SignUp + Application forms
│   ├── views.py            # CRUD + auth + dashboard views
│   ├── urls.py
│   ├── admin.py
│   ├── templates/tracker/  # HTML templates
│   └── static/tracker/     # CSS
├── manage.py
└── requirements.txt
```

## Setup Instructions

1. **Create and activate a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Apply migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a superuser (optional, for admin panel)**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

6. **Open in browser**
   Visit `http://127.0.0.1:8000/` — sign up for a new account, then start
   adding applications. Visit `http://127.0.0.1:8000/admin/` to access the
   admin panel (requires superuser).

## Resume Bullet Points (as used)
- Developed a Django-based application to manage job and internship applications with
  secure user authentication, CRUD operations, status tracking, and search/filter functionality.
- Implemented Django ORM, Forms, and session-based authentication to provide an
  efficient and user-friendly application management system.

## Possible Extensions
- Pagination for large application lists
- Email reminders for upcoming deadlines
- Export applications to CSV/PDF
- REST API using Django REST Framework
- Switch to PostgreSQL for production deployment
