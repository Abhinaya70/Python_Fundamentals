class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def display_details(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department
    def display_department(self):
        print("Department:", self.department)
manager1 = Manager("Kiran", 50000, "Development")
manager1.display_details()
manager1.display_department()