# Interview Management System

A **full-stack Interview Scheduling and Management System** built using **Vue 3 + Django REST Framework**.

This project demonstrates a modern full-stack architecture including:

* Vue reactive UI
* REST APIs using Django
* PostgreSQL database
* JWT Authentication with auto refresh
* Async background tasks using Celery
* Redis as message broker
* File upload support
* Environment-based configuration

The system allows users to manage interviews, upload resumes, and process background jobs for notifications and overdue interview updates.

---

# 🚀 Features

* Secure JWT Authentication
* Interview CRUD operations
* Candidate phone number validation
* Resume upload support
* Debounced search
* Custom delete confirmation modal
* Background tasks with Celery
* Periodic tasks using Celery Beat
* Environment variable configuration
* Axios interceptor for automatic token refresh

---

# 🧱 Tech Stack

## Frontend

* Vue 3 (Composition API)
* Vue Router
* Axios
* Lodash Debounce
* Reactive Form Validation

## Backend

* Django
* Django REST Framework
* PostgreSQL
* JWT Authentication (SimpleJWT)
* Celery
* Redis

---

# 🏗 System Architecture

Vue Frontend
↓
Django REST API
↓
PostgreSQL Database
↓
Celery Worker (Async Processing)
↓
Redis (Broker)

---

# 📁 Project Structure

```
interview-management-system
│
├── backend
│   ├── config
│   ├── tasks
│   ├── manage.py
│   └── README.md
│
├── frontend
│   ├── src
│   └── README.md
│
└── README.md
```

---

# ⚡ Quick Start

Clone repository

```
git clone https://github.com/<your-username>/interview-management-system.git
cd interview-management-system
```

Run backend → see

```
backend/README.md
```

Run frontend → see

```
frontend/README.md
```

---

# 👨‍💻 Author

**Sumit Kushwaha**

Full Stack Python Developer
