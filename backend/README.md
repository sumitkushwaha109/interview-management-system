# Backend (Django REST API)

This backend provides REST APIs for the Interview Management System.

It handles authentication, interview management, file uploads, and background job processing.

---

# ⚙ Tech Stack

* Django
* Django REST Framework
* PostgreSQL
* JWT Authentication
* Celery
* Redis

---

# 📦 Setup Instructions

## 1 Create Virtual Environment

```
python3 -m venv venv
source venv/bin/activate
```

---

## 2 Install Dependencies

```
pip install -r requirements.txt
```

---

## 3 Configure Environment Variables

Create `.env` file from example:

```
cp .env.example .env
```

Example `.env`

```
SECRET_KEY=django-secret-key
DEBUG=True

DB_NAME=meettaskdb
DB_USER=postgres
DB_PASSWORD=password
DB_HOST=127.0.0.1
DB_PORT=5432

REDIS_URL=redis://127.0.0.1:6379/0
```

---

## 4 Run Database Migrations

```
python manage.py makemigrations
python manage.py migrate
```

---

## 5 Create Superuser

```
python manage.py createsuperuser
```

---

## 6 Start Django Server

```
python manage.py runserver
```

Server will run on:

```
http://127.0.0.1:8000
```

---

# 🔐 Authentication

Uses **JWT Authentication (SimpleJWT)**.

Endpoints:

```
POST /api/token/
POST /api/token/refresh/
```

---

# 📡 API Endpoints

## Interviews

```
GET /api/tasks/
POST /api/tasks/
PATCH /api/tasks/{id}/
DELETE /api/tasks/{id}/
```

---

# 📂 Resume Upload

Uploaded resumes are stored in:

```
media/resumes/
```

Serializer exposes resume URL using:

```
resume_url
```

---

# ⚡ Background Tasks

Celery is used for async processing.

## Run Celery Worker

```
celery -A config worker --loglevel=info
```

## Run Celery Beat (scheduler)

```
celery -A config beat --loglevel=info
```

---

# 🔄 Async Tasks

### Interview Notification

Triggered when new interview is created.

```
send_interview_notification
```

### Periodic Job

Runs periodically to update overdue interviews.

```
mark_overdue_interviews
```

---

# 🗄 Database

* PostgreSQL
* Managed via Django ORM
* Schema managed through migrations

---

# 🔒 Environment Security

Sensitive configuration stored in `.env`.

`.env` is excluded using `.gitignore`.

`.env.example` is provided for reference.
