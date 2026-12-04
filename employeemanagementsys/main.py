import logging

from employee_app.manager import EmployeeManager

from employee_app.exceptions import (EmployeeNotFoundError,DuplicateEmployeeError,InvalidEmployeeDataError)

def main():
    manager = EmployeeManager()
    while True:
        print("\n ====== EMPLOYEE MANAGEMENT SYSTEM ======")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Update Salary")
        print("5. Delete Employee")
        print("6. Exit")

        choice = input("Enter your Choice: ").strip()
        if choice == "6":
            print("Exiting Employee Management System....")
            break
        try:
            if choice == "1":
                emp_id = input("Enter Employee ID: ")
                name = input("Enter Employee Name: ")
                salary = float(input("Enter the salary: "))
                manager.add_employee(emp_id,name,salary)
                print("Employee added successfully!!")
            elif choice == "2":
                employees = manager.get_all_employees()
                if not employees:
                    print("No employees found...")
                else:
                    print("\nEmployee Records: ")
                    for employee in employees:
                        print(employee.display())
            elif choice == "3":
                emp_id = input("Enter employee ID: ")
                employee = manager.get_employee(emp_id)
                print("\n Employee Details:")
                print(employee.display())
            elif choice == "4":
                emp_id = input("enter employee ID: ")
                salary = float(input("Enter new salary: "))
                manager.update_employee_salary(emp_id,salary)
                print("Salary updated successfully!")
            elif choice == "5":
                emp_id = input("Enter Employee ID: ")
                manager.delete_employee(emp_id)
                print("Employee Deleted successfully!")
            else:
                print("Invalid menu choice. Please try again.")
                continue
        except(EmployeeNotFoundError,DuplicateEmployeeError,InvalidEmployeeDataError,ValueError) as error:
            print("Error: ",error)
            logging.warning("Operation failed: %s",error)
        except Exception:
            logging.exception("Unexpected application error")
            print("An unexpected error occured.")
        else:
            print("Operation completed successfully.")
        finally:
            print("Operation attempt finished.")

if __name__ == "__main__":
    main()