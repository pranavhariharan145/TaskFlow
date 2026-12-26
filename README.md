# TaskFlow

A full-stack Task Manager web application built with **Django**, **Django Rest Framework (DRF)**, **PostgreSQL**, and **vanilla JavaScript/Fetch**. TaskFlow lets users organize projects, prioritize tasks, filter by status, and sign in with either local credentials or **Google OAuth 2.0**.

---
## Live Demo

- **Web App:** [https://taskflow-3t45.onrender.com/](https://taskflow-3t45.onrender.com/)
- **API Docs (Swagger):** [https://taskflow-3t45.onrender.com/api/docs/](https://taskflow-3t45.onrender.com/api/docs/)

> **Discalimer:** Hosted on Render's free tier, so the first load may take ~30–50 seconds to wake up, Also Postgres DB is valid only for 30 days from date of Deployment.

## Features

- **Modern Dark-Themed UI**
  - Custom landing page featuring a centered hero layout (`Organize. / Prioritize. / Track.`), workspace preview, and tech stack showcase.
  - Dark-themed login and registration screen with an animated pixelated falling-cloud canvas background.
  - Responsive task workspace with live CRUD updates via Fetch API.
- **Authentication & Authorization**
  - Token-based authentication via DRF (`/api/auth/register/`, `/api/auth/token/`).
  - **Google OAuth 2.0** integration powered by `django-allauth`, bridged to DRF tokens.
  - Strict ownership permissions so users can only view and manage their own projects and tasks.
- **RESTful API**
  - Normalized data models (`Project`, `Category`, `Task`).
  - Filtering by status/priority, search, ordering, and pagination.
  - Interactive **Swagger UI** documentation at `/api/docs/`.

---

## Tech Stack

- **Backend:** Python, Django, Django Rest Framework (DRF)
- **Database:** PostgreSQL
- **Authentication:** `django-allauth` (Google OAuth 2.0), DRF TokenAuth
- **Configuration:** `django-environ`
- **API Docs:** `drf-spectacular` (OpenAPI 3 / Swagger UI)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript (Fetch API), HTML5 Canvas

---

## Project Structure

```text
taskflow/
├── config/                 # Django project settings, URLs, WSGI/ASGI
├── tasks/
│   ├── migrations/         # Database migrations
│   ├── static/tasks/       # Static assets (landing page preview image)
│   ├── templates/tasks/    # landing.html and index.html
│   ├── models.py           # Project, Category, and Task models
│   ├── permissions.py      # Ownership permissions
│   ├── serializers.py      # DRF serializers
│   ├── views.py            # Template views & API ViewSets
│   └── tests.py            # Unit and API tests
├── .env                    # Local environment variables (not committed)
├── manage.py
└── requirements.txt
```

---

## Local Setup

### 1. Clone the repository
```bash
git clone git@github.com:pranavhariharan145/TaskFlow.git
cd taskflow
```

### 2. Create and activate a virtual environment
```bash
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Create a `.env` file in the project root:
```env
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=postgres://postgres:yourpassword@localhost:5432/taskflow
```

### 5. Set up PostgreSQL & run migrations
Ensure PostgreSQL is running and a database named `taskflow` exists, then run:
```bash
python manage.py migrate
python manage.py collectstatic --noinput
```

### 6. Start the development server
```bash
python manage.py runserver
```

- **Landing Page:** `http://127.0.0.1:8000/`
- **App / Login:** `http://127.0.0.1:8000/app/`
- **Swagger API Docs:** `http://127.0.0.1:8000/api/docs/`
- **Admin Panel:** `http://127.0.0.1:8000/admin/`

---

## Key API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/api/auth/register/` | Register a new user |
| `POST` | `/api/auth/token/` | Obtain an authentication token |
| `GET` / `POST` | `/api/projects/` | List or create user projects |
| `GET` / `POST` | `/api/tasks/` | List (filterable/paginated) or create tasks |
| `PATCH` / `DELETE` | `/api/tasks/<id>/` | Update or delete a task |
| `GET` | `/api/docs/` | Interactive Swagger documentation |

---

## Running Tests

```bash
python manage.py test
```

---

## License

This project is open source and available for educational and personal use.