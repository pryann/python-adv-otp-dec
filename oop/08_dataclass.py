from dataclasses import dataclass, field


@dataclass(slots=True, order=True)
class Person:
    sort_index: int = field(init=False, repr=False)
    first_name: str
    last_name: str
    age: int
    school: str = "Berklee"

    def __post_init__(self):
        object.__setattr__(self, "sort_index", self.age)


p = Person("John", "Doe", 33)
print(p.first_name)
print(p)
p2 = Person("John", "Doe", 32)
print(p == p2)
print(p > p2)
# p.job = "teacher"
