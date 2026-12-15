class Employee:
    company = "Techcorp"
    employee_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.employee_count += 1

    @classmethod
    def get_company_info(cls):
        return f"The {cls.company} company employees count: {cls.employee_count}."


print(Employee.get_company_info())
emp = Employee("John Doe", 200_000)
print(Employee.get_company_info())
