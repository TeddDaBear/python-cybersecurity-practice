class Employee:
    company = "Cyberguard"
    status = "Active"

    def __init__(self, name, employee_id, dept, salary):
        self.name = name
        self.employee_id = employee_id
        self.dept = dept
        self.salary = salary

    def change_dept(self, new_dept):
        self.dept = new_dept
        return self

    def increase_salary(self, amount):
        self.salary += amount
        return self

    def decrease_salary(self, amount):
        self.salary -= amount
        return self

    def change_status(self, new_status):
        self.status = new_status
        return self

    def transfer_salary(self, recipient, amount):
        self.salary -= amount
        recipient.salary += amount
        return self

    def display(self):
        print("Employee Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Employee Dept:", self.dept)
        print("Employee Salary:", self.salary)
        print("Employee Status:", self.status)
        print("Company:", self.company)
        print("------------------------")


# Register employees
james = Employee("James", "EMP001", "IT", 250000)
david = Employee("David", "EMP002", "Finance", 300000)
sarah = Employee("Sarah", "EMP003", "HR", 280000)


# Update employee information
james.change_dept("HQ")
sarah.increase_salary(50000)
david.decrease_salary(20000)
sarah.change_status("Inactive")

# Company name update
james.company = "TechGuard"
james.status = "On Leave"

# Transfer salary
james.transfer_salary(david, 50000)


# Display employee information
james.display()
david.display()
sarah.display()
