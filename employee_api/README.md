# Employee Management REST API

## Project Description
A REST API built using Django REST Framework and PostgreSQL to manage employee records. Includes JWT authentication, user registration, role-based authorization, and external REST API integration.

## Technologies
- Python
- Django & Django REST Framework
- PostgreSQL
- Simple JWT
- Requests
- Postman

## Features
- Employee CRUD operations
- User registration and JWT authentication
- Role-based authorization
- Input validation
- External API integration
- Error and timeout handling

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/employees/` | List employees |
| POST | `/employees/` | Add employee |
| PUT/PATCH | `/employees/{id}/` | Update employee |
| DELETE | `/employees/{id}/` | Delete employee |
| POST | `/register/` | Register user |
| POST | `/api/token/` | Generate JWT tokens |
| POST | `/api/token/refresh/` | Refresh token |
| GET | `/admin-only/` | Admin access |
| GET | `/external-users/` | Fetch external users |

## External API Integration
- API: JSONPlaceholder
- URL: `https://jsonplaceholder.typicode.com/users`
- Service file: `services/external_api.py`
- Uses Requests to fetch and validate JSON data.
- External endpoint is protected using JWT authentication.
- Handles connection errors, invalid responses, and timeouts.

## Setup

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure PostgreSQL and create the `.env` file.
5. Run migrations:

```bash
python manage.py migrate
```

6. Start the server:

```bash
python manage.py runserver
```

## Testing
Tested using Postman:
- Employee CRUD operations
- User registration and JWT authentication
- Protected endpoints
- External API integration
- Error and timeout handling

## Security
- Django password hashing
- JWT authentication
- Environment variables for sensitive settings
- `.env` excluded from GitHub