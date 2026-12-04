
import unittest

from employee_app.manager import EmployeeManager
from employee_app.exceptions import (
    DuplicateEmployeeError,
    EmployeeNotFoundError,
    InvalidEmployeeDataError
)


class TestEmployeeManager(unittest.TestCase):

    # Create a fresh manager before every test
    def setUp(self):
        self.manager = EmployeeManager()

    # Test 1: Add an employee
    def test_add_employee(self):
        employee = self.manager.add_employee("E101", "Ravi", 25000)
        self.assertEqual(employee.name, "Ravi")
        self.assertEqual(employee.salary, 25000)

    # Test 2: Do not allow duplicate employee IDs
    def test_duplicate_employee(self):
        self.manager.add_employee("E101", "Ravi", 25000)
        with self.assertRaises(DuplicateEmployeeError):
            self.manager.add_employee("E101", "Kiran", 30000)

    # Test 3: Search for an existing employee
    def test_get_employee(self):
        self.manager.add_employee("E101", "Ravi", 25000)
        employee = self.manager.get_employee("E101")
        self.assertEqual(employee.name, "Ravi")

    # Test 4: Handle an employee that does not exist
    def test_employee_not_found(self):
        with self.assertRaises(EmployeeNotFoundError):
            self.manager.get_employee("E999")

    # Test 5: Update employee salary
    def test_update_salary(self):
        self.manager.add_employee("E101", "Ravi", 25000)
        self.manager.update_employee_salary("E101", 30000)
        employee = self.manager.get_employee("E101")
        self.assertEqual(employee.salary, 30000)

    # Test 6: Do not allow a negative salary
    def test_invalid_salary(self):
        with self.assertRaises(InvalidEmployeeDataError):
            self.manager.add_employee("E101", "Ravi", -5000)

    # Test 7: Delete an employee
    def test_delete_employee(self):
        self.manager.add_employee("E101", "Ravi", 25000)
        self.manager.delete_employee("E101")
        self.assertEqual(self.manager.get_all_employees(), [])

    # Test 8: Check the employee list when it is empty
    def test_empty_employee_list(self):
        employees = self.manager.get_all_employees()
        self.assertEqual(employees, [])

    # Test 9: Do not allow an empty employee name
    def test_empty_name(self):
        with self.assertRaises(InvalidEmployeeDataError):
            self.manager.add_employee("E101", "", 25000)

    # Test 10: Do not allow zero salary
    def test_zero_salary(self):
        with self.assertRaises(InvalidEmployeeDataError):
            self.manager.add_employee("E101", "Ravi", 0)

    def test_update_missing_employee(self):
        with self.assertRaises(EmployeeNotFoundError):
            self.manager.update_employee_salary("E999", 30000)

    # Test 12: Do not delete a missing employee
    def test_delete_missing_employee(self):
        with self.assertRaises(EmployeeNotFoundError):
            self.manager.delete_employee("E999")


if __name__ == "__main__":
    unittest.main()
