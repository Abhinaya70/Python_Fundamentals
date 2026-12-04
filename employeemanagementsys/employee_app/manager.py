import logging

from employee_app.emp import Employee
from employee_app.exceptions import (EmployeeNotFoundError,DuplicateEmployeeError)
logging.basicConfig(
    level = logging.INFO,
    format = "%(levelname)s: %(message)s"
)
class EmployeeManager:
    def __init__(self):
        self.employees ={}

    def add_employee(self, emp_id, name, salary):
        if emp_id in self.employees:
            raise DuplicateEmployeeError("Employee ID already exists")
        employee = Employee(emp_id,name,salary)
        self.employees[emp_id] = employee
        logging.info("Employee added: %s",emp_id)
        return employee
    
    def get_employee(self,emp_id):
        if emp_id not in self.employees:
            raise EmployeeNotFoundError("Employee not found")
        return self.employees[emp_id]
    
    def get_all_employees(self):
        return list(self.employees.values())
    
    def update_employee_salary(self,emp_id,salary):
        employee = self.get_employee(emp_id)
        employee.update_salary(salary)
        logging.info("Salary updated for: %s",emp_id)
        return employee
    
    def delete_employee(self, emp_id):
        if emp_id not in self.employees:
            raise EmployeeNotFoundError("Employee not found")
        del self.employees[emp_id]
        logging.info("Employee deleted: %s", emp_id)