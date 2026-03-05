# Frontend (Vue 3)

Vue 3 single-page application for Interview Management System.

---

# ⚙ Tech Stack

* Vue 3 (Composition API)
* Vue Router
* Axios
* Lodash Debounce

---

# 📦 Setup

## 1 Install Dependencies

```
npm install
```

---

## 2 Start Development Server

```
npm run dev
```

Application runs at:

```
http://localhost:5173
```

---

# 🚀 Features

* Interview Dashboard
* Create / Update / Delete interviews
* Resume upload support
* Debounced search
* Reactive form validation
* Custom confirmation modal for delete
* JWT auto refresh using Axios interceptors

---

# 🔐 Authentication

JWT tokens stored in local storage.

Axios interceptor automatically:

* attaches access token
* refreshes token on expiry
* retries failed requests

---

# 📡 API Configuration

API base URL configured in:

```
src/services/api.js
```

Example:

```
http://127.0.0.1:8000/api/
```

---

# 📁 Folder Structure

```
src
│
├── components
├── pages
├── router
├── services
│   └── api.js
└── App.vue
```

---

# 🏗 Build Production

```
npm run build
```

This creates optimized production build in:

```
dist/
```
