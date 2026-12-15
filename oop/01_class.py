# print(type([1, 2, 3]))
# print(type(1))


class Student:
    __slots__ = ("first_name", "last_name", "__neptun_code", "subjects")
    students = []

    def __init__(self, first_name, last_name, neptun_code, subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.subjects = subjects
        self.__neptun_code = neptun_code
        Student.students.append(self)

    def credits(self):
        earn_credits = round(sum(i["credit"] for i in self.subjects if i["grade"] > 1), 2)
        return f"{self.__neptun_code} earn: {earn_credits} credit(s)"

    def __average(self):
        avg = round(sum(i["grade"] for i in self.subjects) / len(self.subjects), 2)
        return f"{self.__neptun_code} avg: {avg}"


jane = Student(
    "Jane",
    "Doe",
    "ABC123",
    [
        {"subject": "Math", "credit": 5, "grade": 1},
        {"subject": "Physics", "credit": 6, "grade": 2},
        {"subject": "Algo", "credit": 7, "grade": 3},
    ],
)
print(jane.first_name)
print(jane.last_name)
print(type(jane))

jane.first_name = "Jenny"
print(jane.first_name)
# alternative:
setattr(jane, "first_name", "Jane")
print(getattr(jane, "first_name"))

# jane.age = 33
# print(jane.age)

print(jane.subjects)
# print(jane.__neptun_code)
print(jane.credits())
# john = Student("John", "Doe")
# print(john.first_name, john.last_name)
# # type, memory address only
# print(john)

# print(john.students)
# print(Student.students)

print(jane._Student__neptun_code)

# print(jane.__average())

print(jane._Student__average())
