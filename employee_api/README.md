# Employee Management REST API

## Project Description
A REST API developed using Django REST Framework and PostgreSQL to manage employee records. It supports creating, viewing, updating, and deleting employee details.

## Technologies Used
- Python
- Django
- Django REST Framework
- PostgreSQL
- Postman

## Employee Details
- Name
- Email
- Department
- Salary

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/employees/` | Get all employees |
| GET | `/api/employees/{id}/` | Get employee by ID |
| POST | `/api/employees/` | Add employee |
| PUT | `/api/employees/{id}/` | Update employee |
| PATCH | `/api/employees/{id}/` | Update selected details |
| DELETE | `/api/employees/{id}/` | Delete employee |

## Setup Instructions

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install django djangorestframework "psycopg[binary]"
```

4. Create a PostgreSQL database named `employee_db`.
5. Configure database credentials in `settings.py`.
6. Run migrations:

```bash
python manage.py migrate
```

7. Start the server:

```bash
python manage.py runserver
```

API URL: `http://127.0.0.1:8000/api/employees/`

## Testing
API endpoints were tested using Postman, including CRUD operations and invalid data scenarios.
