from employee_app.exceptions import InvalidEmployeeDataError
class Employee:
    def __init__(self,emp_id,name,salary):
        if not emp_id or not emp_id.strip():
            raise InvalidEmployeeDataError("Employee ID cannot be empty")
        if not name or not name.strip():
            raise InvalidEmployeeDataError("Employee name cannot be empty")
        if salary <= 0:
            raise InvalidEmployeeDataError("Salary must be greater than zero")
        self.name = name.strip()
        self.emp_id = emp_id.strip()
        self.salary = salary
    def update_salary(self,new_salary):
        if new_salary <=0:
            raise InvalidEmployeeDataError("Salary must be greater than zero")
        self.salary = new_salary
    def display(self):
        return (
            f"ID: {self.emp_id}, "
            f"Name: {self.name}, "
            f"Salary: {self.salary}"
        )