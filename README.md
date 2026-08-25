# FastAPI User Management API

A RESTful backend API for user management built with **FastAPI**, **MongoDB**, and **JWT authentication**.

The project supports user registration and login, role-based authorization, profile management, admin user management, pagination, filtering, soft deletion, and public user statistics.

## Features

* User registration and login
* JWT authentication
* Role-based authorization (`client` and `admin`)
* Secure password hashing using Argon2
* User profile retrieval and updates
* Admin user management
* Pagination and filtering
* Soft deletion
* Public user statistics
* Request validation using Pydantic
* Interactive API documentation with Swagger UI

## Tech Stack

* Python
* FastAPI
* MongoDB Atlas
* PyMongo
* Pydantic
* PyJWT
* Argon2
* Uvicorn

## API Endpoints

### Authentication

| Method | Endpoint    | Description                          |
| ------ | ----------- | ------------------------------------ |
| POST   | `/register` | Register a new client                |
| POST   | `/login`    | Login and receive a JWT access token |

### Users

| Method | Endpoint           | Access        | Description                      |
| ------ | ------------------ | ------------- | -------------------------------- |
| GET    | `/users/me`        | Authenticated | Get current user's profile       |
| PUT    | `/users/me`        | Authenticated | Update current user's profile    |
| POST   | `/users`           | Admin         | Create a client or admin         |
| GET    | `/users`           | Admin         | List, filter, and paginate users |
| PUT    | `/users/{user_id}` | Admin         | Update a user                    |
| DELETE | `/users/{user_id}` | Admin         | Soft-delete a user               |

### Statistics

| Method | Endpoint             | Description                               |
| ------ | -------------------- | ----------------------------------------- |
| GET    | `/stats/count`       | Get total number of active users          |
| GET    | `/stats/average-age` | Get average age of active users           |
| GET    | `/stats/top-cities`  | Get the top 3 cities by active user count |

## Authentication

After a successful login, the API returns a JWT access token.

Protected endpoints require the token to be sent using the Bearer authentication scheme:

```text
Authorization: Bearer <access_token>
```

Public registration always creates a user with the `client` role. Only administrators can create users with the `admin` role or change user roles.

## Pagination and Filtering

The admin user listing supports pagination:

```text
GET /users?page=1&limit=10
```

It also supports filtering by fields such as:

```text
GET /users?city=Tripoli
GET /users?type=client
GET /users?age=25
GET /users?first_name=John
GET /users?email=john@example.com
```

Filters can be combined with pagination.

## Soft Delete

Deleting a user does not permanently remove the MongoDB document.

Instead, the user is marked with:

```text
is_deleted = true
deleted_at = <timestamp>
```

Soft-deleted users cannot log in and are excluded from normal user listings and public statistics.

## Environment Variables

Create a `.env` file in the project root based on `.env.example`.

```env
MONGODB_URL=your_mongodb_connection_string
DATABASE_NAME=fastapi_user_management

JWT_SECRET_KEY=your_secret_key
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

The real `.env` file is excluded from Git and should never be committed.

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd fastapi-user-management
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Configure the environment variables in `.env`, then start the development server:

```bash
python -m uvicorn app.main:app --reload
```

The API will run at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically provides interactive Swagger documentation.

After starting the server, open:

```text
http://127.0.0.1:8000/docs
```

You can register/login through Swagger and use the **Authorize** button to test protected endpoints with a JWT.

## Project Structure

```text
fastapi-user-management/
│
├── app/
│   ├── models/
│   ├── routes/
│   ├── schemas/
│   ├── security/
│   ├── services/
│   ├── config.py
│   ├── database.py
│   └── main.py
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Security

* Passwords are hashed using Argon2 before being stored.
* JWT tokens are used for authenticated requests.
* Sensitive credentials are stored in environment variables.
* Clients cannot assign or promote themselves to the admin role.
* Admin-only endpoints are protected with role-based authorization.
* Deleted users are prevented from logging in.
