class Employee:
    __slots__ = ("first_name", "last_name", "job", "__salary")

    def __init__(self, first_name, last_name, job, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.job = job
        self.__salary = salary

    @property
    def salary(self):
        return round(self.__salary, 2)

    @salary.setter
    def salary(self, value):
        top_salary = 120_000
        self.__salary = min(value, top_salary)

    @salary.deleter
    def salary(self):
        print("Person not paid")
        del self.__salary


person = Employee("John", "Doe", "engineer", 100_000.569)
print(person.salary)
person.salary = 110_000
print(person.salary)
del person.salary
# print(person.salary)
# print(person.get_salary())
# person.set_salary(130_000)
# print(person.get_salary())
