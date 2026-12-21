# Employee Management REST API

## Project Description
A REST API developed using Django REST Framework and PostgreSQL to manage employee records. It supports creating, viewing, updating, and deleting employee details.

The project also implements JWT-based authentication, user registration, and role-based authorization to secure API endpoints.

## Technologies Used
- Python
- Django
- Django REST Framework
- PostgreSQL
- Simple JWT
- Postman

## Employee Details
- Name
- Email
- Department
- Salary

## Features
- Employee CRUD operations
- User registration
- Secure password hashing
- JWT login and token refresh
- Protected API endpoints
- Role-based authorization (Admin and Regular User)
- Input validation
- Environment variable configuration

## API Endpoints

### Employee APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/employees/` | Get all employees |
| GET | `/employees/{id}/` | Get employee by ID |
| POST | `/employees/` | Add employee |
| PUT | `/employees/{id}/` | Update employee |
| PATCH | `/employees/{id}/` | Update selected details |
| DELETE | `/employees/{id}/` | Delete employee |

### Authentication APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/register/` | Register a new user |
| POST | `/api/token/` | Login and generate JWT tokens |
| POST | `/api/token/refresh/` | Refresh access token |

### Authorization API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/admin-only/` | Admin-only access |

## Setup Instructions

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a PostgreSQL database named `employee_db`.
5. Create a `.env` file in the project root and configure the required environment variables:

```env
SECRET_KEY=your_secret_key
DB_NAME=employee_db
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
```

6. Run migrations:

```bash
python manage.py migrate
```

7. Create an admin account if required:

```bash
python manage.py createsuperuser
```

8. Start the server:

```bash
python manage.py runserver
```

## Authentication

JWT authentication is used to protect API endpoints.

1. Register a user using `/register/`.
2. Login using `/api/token/`.
3. Obtain the access and refresh tokens.
4. Include the access token in the Authorization header:

`Authorization: Bearer <access_token>`

## Role-Based Authorization

- Regular users can access protected Employee APIs.
- Admin users can access Employee APIs and the admin-only endpoint.
- Unauthorized requests receive HTTP 401.
- Authenticated users without permission receive HTTP 403.

## Error Handling

| Status Code | Description |
|---|---|
| 200 | Successful request |
| 201 | Resource created |
| 204 | Resource deleted |
| 400 | Invalid input |
| 401 | Unauthorized |
| 403 | Forbidden |

## Testing

API endpoints are tested using Postman, including:
- Employee CRUD operations
- User registration and login
- Valid and invalid credentials
- JWT token authentication
- Protected endpoint access
- Role-based permissions
- Invalid input scenarios

## Security
- Passwords are hashed using Django's built-in authentication system.
- Secret keys and database credentials are stored in environment variables.
- The `.env` file must not be uploaded to GitHub.