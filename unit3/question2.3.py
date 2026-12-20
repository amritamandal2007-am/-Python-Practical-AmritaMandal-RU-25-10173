# University Employee & Payroll System
# Base Class
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)


# Full Time Employee
class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary,
                 hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):
        super().display_info()
        print("Employee Type: Full Time")
        print("Salary:", self.calculate_salary())


# Part Time Employee
class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate,
                 hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        super().display_info()
        print("Employee Type: Part Time")
        print("Salary:", self.calculate_salary())


# Intern
class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend,
                 attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

    def display_info(self):
        super().display_info()
        print("Employee Type: Intern")
        print("Salary:", self.calculate_salary())


# Create mixed employee objects
employees = [
    FullTimeEmployee(101, "Rahul", "IT", 30000, 5000, 3000, 2000),
    PartTimeEmployee(102, "Priya", "HR", 500, 40),
    Intern(103, "Amit", "Development", 10000, 0.9)
]


# Monthly Payroll Report
print("\n========== MONTHLY PAYROLL REPORT ==========")

total_expenditure = 0

for emp in employees:
    emp.display_info()
    salary = emp.calculate_salary()
    total_expenditure += salary
    print("--------------------------------------------")

print("Total Employees:", len(employees))
print("Total Monthly Expenditure:", total_expenditure)
print("============================================")
