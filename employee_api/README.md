# Employee Management REST API

## Project Description

A REST API built using Django REST Framework and PostgreSQL to manage employee records. It includes JWT authentication, user registration, role-based authorization, API versioning, pagination, filtering, searching, ordering, API documentation, and external REST API integration.

## Technologies

- Python
- Django
- Django REST Framework
- PostgreSQL
- Simple JWT
- drf-spectacular
- django-filter
- Requests
- Postman

## Features

- Employee CRUD operations (Create, Read, Update, Delete)
- User registration and JWT authentication
- Role-based authorization
- Input validation
- External API integration
- Error and timeout handling
- API versioning (V1 and V2)
- Pagination
- Filtering
- Searching
- Ordering
- OpenAPI schema generation
- Swagger UI documentation

## API Endpoints

### Employee Management

| Method | Endpoint | Description |
|---|---|---|
| GET | `/employees/` | List employees |
| POST | `/employees/` | Add employee |
| GET | `/employees/{id}/` | Retrieve an employee |
| PUT/PATCH | `/employees/{id}/` | Update an employee |
| DELETE | `/employees/{id}/` | Delete an employee |

### Versioned Employee Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/employees/` | List V1 employees |
| GET | `/api/v2/employees/` | List V2 employees |

Both versions currently use the same employee functionality. They are maintained through separate versioned URLs.

### Authentication and Other Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/register/` | Register user |
| POST | `/api/token/` | Generate JWT tokens |
| POST | `/api/token/refresh/` | Refresh access token |
| GET | `/admin-only/` | Admin-only access |
| GET | `/external-users/` | Fetch external users |

The registration, admin-only, and external-user endpoints are also available through the V1 and V2 URL prefixes.

## API Features

### Pagination

Pagination divides large employee records into smaller pages.

- Page size: 10 records
- Example: `/employees/?page=1`

### Filtering

Filtering retrieves records based on specific field values.

Supported fields:
- Department
- Name
- Email

Example:

`/employees/?department=IT`

### Searching

Searching allows employees to be searched using matching text.

Supported fields:
- Name
- Email
- Department

Example:

`/employees/?search=Rahul`

### Ordering

Ordering sorts employee records based on selected fields.

Supported fields:
- Name
- Email
- Department
- Salary

Examples:

`/employees/?ordering=name`

`/employees/?ordering=-salary`

The minus sign indicates descending order.

## API Versioning

The project uses URL Path Versioning.

- V1: `/api/v1/`
- V2: `/api/v2/`

Example:

- `/api/v1/employees/`
- `/api/v2/employees/`

This allows different API versions to be maintained while preserving compatibility for existing clients.

## API Documentation

API documentation is generated using drf-spectacular and OpenAPI.

| Documentation | Endpoint |
|---|---|
| V1 Swagger UI | `/api/docs/v1/` |
| V2 Swagger UI | `/api/docs/v2/` |
| V1 OpenAPI Schema | `/api/schema/v1/` |
| V2 OpenAPI Schema | `/api/schema/v2/` |

The Swagger UI allows developers to explore available endpoints, HTTP methods, parameters, and request/response formats.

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

4. Configure PostgreSQL and create the `.env` file with the required project settings.
5. Run migrations:

```bash
python manage.py migrate
```

6. Start the development server:

```bash
python manage.py runserver
```

The API will be available at:

`http://127.0.0.1:8000/`

## Authentication

The project uses JWT authentication.

1. Register a user using `/register/`.
2. Generate access and refresh tokens using `/api/token/`.
3. Include the access token in the Authorization header.

```text
Authorization: Bearer <access_token>
```

4. Use `/api/token/refresh/` to obtain a new access token.

## Testing

Postman testing of the complete API functionality, including CRUD operations, authentication, authorization, pagination, filtering, searching, ordering, versioning, and error handling, is scheduled as the final project verification stage.

## Security

- Django password hashing
- JWT authentication
- Role-based permissions
- Environment variables for sensitive settings
- `.env` excluded from GitHub