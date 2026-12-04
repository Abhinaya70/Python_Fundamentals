class Employee:
    def __init__(self, name, age, role):
        self.name = name
        self.age = age
        self.role = role
    def display_details(self):
        print("Employee Name:", self.name)
        print("Age:", self.age)
        print("Role:", self.role)
employee1 = Employee("Kiran", 23, "Python Developer")
employee2 = Employee("Ravi", 25, "Data Analyst")
employee1.display_details()
print()
employee2.display_details()
