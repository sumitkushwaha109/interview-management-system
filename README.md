# Interview Management System

A full-stack production-style Interview Scheduling and Management System built using:

- Vue 3 (Composition API)
- Django REST Framework
- PostgreSQL
- JWT Authentication (Auto Refresh)
- Celery + Redis (Async Tasks)
- File Upload Support
- Environment-based Configuration

This project demonstrates modern full-stack architecture with clean separation of concerns, background processing, and secure authentication handling.

---

# 🚀 Project Overview

The system allows authenticated users to:

- Create interviews
- Update interview details
- Upload resumes (PDF / Image)
- Delete interviews with custom confirmation modal
- Search interviews with debounced API calls
- Automatically refresh expired JWT tokens
- Run background tasks via Celery
- Automatically update overdue interviews

---

# 🧱 Tech Stack

## Frontend
- Vue 3 (Composition API)
- Vue Router
- Axios (with interceptors)
- Debounced Search
- Reactive Form Validation
- Custom UI Modals

## Backend
- Django
- Django REST Framework
- PostgreSQL
- JWT (SimpleJWT)
- Celery (Async tasks)
- Redis (Broker & Result backend)

---

# 🏗 Architecture

Frontend (Vue SPA)
        ↓
REST API (Django DRF)
        ↓
PostgreSQL Database
        ↓
Celery Worker (Async)
        ↓
Redis (Broker)

---

# 🔐 Authentication Flow

- Login returns:
  - Access Token (short lifetime)
  - Refresh Token (long lifetime)

- Axios interceptor:
  - Automatically attaches access token
  - On 401 → calls refresh endpoint
  - Updates token
  - Retries failed request

This prevents forced logout on token expiry.

---

# ⚙ Backend Features

## 1️⃣ Interview Model

Fields:

- Candidate Name
- Phone Number (validated)
- Title
- Description
- Status
- Schedule Date
- Resume Upload
- User (ForeignKey)
- Created At

Phone number validated at serializer level.

---

## 2️⃣ JWT Authentication

Implemented using Django SimpleJWT.

Features:

- Access token expiry handling
- Refresh token rotation
- Secure endpoint protection
- Auto refresh from frontend

---

## 3️⃣ Celery Integration

Async tasks implemented:

### On Interview Creation
- Background notification task triggered
- Simulated heavy processing

### Periodic Task (Celery Beat)
- Checks overdue interviews
- Automatically updates status

Demonstrates:
- Async processing
- Background scheduling
- Separation of concerns

---

## 4️⃣ File Upload

- Resume upload using FileField
- Multipart form handling
- Resume URL exposed via serializer
- Media configuration enabled

---

## 5️⃣ Environment Configuration

Sensitive data moved to `.env` file.

Example variables:

- SECRET_KEY
- DB Credentials
- JWT lifetime
- Redis URL

`.env` excluded via `.gitignore`.

`.env.example` provided for setup guidance.

---

# 🎨 Frontend Features

## 1️⃣ Modern Dashboard UI

- Clean table layout
- Status badges
- Loading states
- Toast notifications

---

## 2️⃣ Reactive Validation

- Inline error messages
- Red border invalid fields
- Disabled save button
- Prevents unnecessary API calls

---

## 3️⃣ Debounced Search

Implemented using lodash debounce.

Prevents excessive API calls while typing.

---

## 4️⃣ Custom Delete Modal

Replaced browser confirm with:

- Animated modal
- Loading state
- Safe confirmation

---

# 🗄 Database

- PostgreSQL
- Managed via Django ORM
- No raw SQL
- No stored procedures
- Migration-driven schema

---

# 🔄 Async Flow Example

1. User creates interview
2. Backend saves record
3. Celery task triggered
4. Worker processes notification
5. Periodic scheduler checks overdue interviews

---

# 📦 Setup Instructions

## Backend Setup

1. Create virtual environment
2. Install dependencies
