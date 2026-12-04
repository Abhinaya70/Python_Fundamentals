# Employee Management System

## 1. Project Overview

The Employee Management System is a modular Python application designed to manage employee records.

It allows users to add, view, search, update and delete employee information.

## 2. Technologies Used

- Python 3
- Object-Oriented Programming
- Modules and Packages
- Exception Handling
- Custom Exceptions
- Logging
- unittest

## 3. Project Structure

```text
EmployeeManagementSystem/
│
├── main.py
├── README.md
│
├── employee_app/
│   ├── __init__.py
│   ├── employee.py
│   ├── manager.py
│   └── exceptions.py
│
└── tests/
    ├── __init__.py
    └── test_manager.py
```

## 4. Features

1. Add new employees.
2. View all employees.
3. Search employees by ID.
4. Update employee salaries.
5. Delete employee records.
6. Validate employee information.
7. Handle runtime errors and custom exceptions.
8. Record application activities using logging.
9. Perform automated unit testing.

## 5. Setup Instructions

1. Install Python 3.
2. Clone or download the project repository.
3. Open the project folder in VS Code.
4. Open the terminal in the project root directory.

No external Python packages are required.

## 6. Run the Application

```bash
python main.py
```

## 7. Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

## 8. Testing

The application includes automated tests for:

- Employee creation.
- Duplicate employee IDs.
- Employee searching.
- Invalid employee IDs.
- Salary updates.
- Invalid salaries.
- Employee deletion.
- Empty employee lists.
- Empty employee names.
- Zero salary.
- Updating nonexistent employees.
- Deleting nonexistent employees.

## 9. Learning Outcomes

- Understanding modules, imports and packages.
- Organizing applications into separate files.
- Creating reusable Python classes and methods.
- Implementing custom exception classes.
- Handling errors using try, except, else and finally.
- Debugging with breakpoints, logging and tracebacks.
- Writing automated tests using unittest.
- Testing normal, invalid and edge-case scenarios.