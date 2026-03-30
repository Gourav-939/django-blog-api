# Django Blog API

A fully functional REST API built using Django and Django REST Framework with authentication and permissions.

---

## Features

* User Registration API
* Login with Token Authentication
* Create, Read, Update, Delete (CRUD) Blog Posts
* Permissions (Only author can edit/delete posts)
* RESTful API design

---

## Tech Stack

* Python
* Django
* Django REST Framework
* SQLite
* Git & GitHub

---

## API Endpoints

| Method | Endpoint         | Description                 |
| ------ | ---------------- | --------------------------- |
| POST   | /api/register/   | Register user               |
| POST   | /api/login/      | Login & get token           |
| GET    | /api/posts/      | Get all posts               |
| POST   | /api/posts/      | Create post (auth required) |
| PUT    | /api/posts/<id>/ | Update post                 |
| DELETE | /api/posts/<id>/ | Delete post                 |

---

## Authentication

Use Token Authentication:

Authorization Header:
Token your_token_here

---

## Setup Instructions

1. Clone repository
2. Create virtual environment
3. Install dependencies

pip install -r requirements.txt

4. Run migrations

python manage.py migrate

5. Start server

python manage.py runserver

---

## Future Improvements

* JWT Authentication
* Pagination
* Search & Filtering
* User Profile API
* Frontend Integration

---

## Author

Gourav Singh
