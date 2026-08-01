# Productivity App — Full Auth Flask Backend

A Flask REST API backend for a personal productivity app. Users can sign up, log in, and manage their own private notes. Built as the Summative Lab for Full Auth Flask Backend.

## Description

This project is a full-stack-ready backend that demonstrates:

- User authentication (sign up, log in, log out) using **session-based auth**
- Secure password storage with **Flask-Bcrypt**
- A **one-to-many** relationship between Users and Notes
- Full **CRUD** for Notes, restricted to the note's owner
- **Pagination** on the notes list endpoint
- Database modeling and migrations with **SQLAlchemy** and **Flask-Migrate**
- Request/response serialization with **Marshmallow**
- Seed data generated with **Faker**

## Tech Stack

- Python 3 / Flask 2.2.2
- Flask-SQLAlchemy 3.0.3
- Flask-Migrate 4.0.0
- Flask-RESTful 0.3.9
- Marshmallow 3.20.1
- Flask-Bcrypt 1.0.1
- Faker 15.3.2 (for seeding)

## Project Structure

```
productivity-app/
│
├── Pipfile
├── README.md
│
├── server/
│   ├── app.py
│   ├── config.py
│   ├── models.py
│   ├── seed.py
│   ├── routes.py
│   └── __init__.py
│
├── migrations/
│
└── instance/
    └── app.db
```

## Installation

Clone the repository and install dependencies with Pipenv:

```bash
git clone <REPO>
cd productivity-app
pipenv install
pipenv shell
```

Dependencies installed by `pipenv install`:

```bash
pipenv install flask==2.2.2
pipenv install flask-sqlalchemy==3.0.3
pipenv install flask-migrate==4.0.0
pipenv install flask-restful==0.3.9
pipenv install marshmallow==3.20.1
pipenv install flask-bcrypt==1.0.1
pipenv install faker==15.3.2
```

## Database Setup

Initialize and run migrations from inside the `server/` directory:

```bash
cd server
pipenv run flask db init         
pipenv run flask db migrate -m "initial migration"
pipenv run flask db upgrade
```

Check the current migration status at any time:

```bash
pipenv run flask db current
```

## Seeding the Database

Populate the database with sample users and notes using Faker:

```bash
pipenv run python -m server.seed
```

This creates several users, each with several notes, so pagination and ownership checks can be tested right away.

## Running the Server

From inside the `server/` directory (with the FLASK_APP environment variable pointing to `app.py`), run:

```bash
pipenv run flask run
```

The server runs at:

```
http://127.0.0.1:5000
```


## Data Models

**User**
| Field         | Type    |
|---------------|---------|
| id            | Integer |
| username      | String  |
| password_hash | String  |

**Note**
| Field       | Type     |
|-------------|----------|
| id          | Integer  |
| title       | String   |
| content     | String   |
| created_at  | DateTime |
| user_id     | Integer (FK → User.id) |

Relationship: one `User` has many `Notes`.

## Authentication

Session-based authentication is used. Cookies issued on login/signup must be included on subsequent requests (e.g. "Send cookies" enabled in Thunder Client / Postman).

| Method | Endpoint          | Description                          |
|--------|-------------------|---------------------------------------|
| POST   | `/signup`         | Create a new user account             |
| POST   | `/login`           | Log in and start a session            |
| POST   | `/logout`          | Log out and end the session           |
| GET    | `/check_session`   | Return the currently logged-in user   |

**Signup / Login request body:**

```json
{
  "username": "grace",
  "password": "12345"
}
```

## Notes Endpoints

All notes endpoints require an active session. Each user can only view, edit, or delete their **own** notes — attempting to access another user's note returns `403 Forbidden`.

| Method | Endpoint         | Description                     |
|--------|------------------|----------------------------------|
| GET    | `/notes`         | List the logged-in user's notes (paginated) |
| GET    | `/notes/<id>`    | Get a single note by id          |
| POST   | `/notes`         | Create a new note                |
| PATCH  | `/notes/<id>`    | Update an existing note          |
| DELETE | `/notes/<id>`    | Delete a note                    |

### Pagination

`GET /notes` accepts `page` and `per_page` query parameters:

```
GET /notes?page=1&per_page=10
```

Response shape:

```json
{
  "page": 1,
  "pages": 3,
  "items": [
    {
      "id": 1,
      "title": "Grocery list",
      "content": "Eggs, milk, bread",
      "created_at": "2026-08-01T12:00:00",
      "user_id": 1
    }
  ]
}
```

### Example: Create a note

```
POST /notes
Content-Type: application/json
```

```json
{
  "title": "Grocery list",
  "content": "Eggs, milk, bread"
}
```

## Authorization Rules

Every protected route follows the same two checks:

1. Is there a logged-in user (valid session)?
   - No → `401 Unauthorized`
2. Does the requested note belong to that user?
   - No → `403 Forbidden`

## Git Workflow

This project was built using feature branches merged into `main`:

- `feature-models`
- `feature-auth`

