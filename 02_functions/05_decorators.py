from random import randint
from time import perf_counter


def basic_decorator(fn):
    def wrapper():
        print("start wrapper")
        fn()
        print("end wrapper")

    return wrapper


@basic_decorator
def say_hi():
    print("Hi")


say_hi()

# result = basic_decorator(say_hi)
# result()

# basic_decorator(say_hi)()


def performance_meter(fn):
    def wrapper():
        start = perf_counter()
        fn()
        print(perf_counter() - start, "sec")

    return wrapper


@performance_meter
def exc():
    return [randint(1, 1_000_000) for _ in range(10_000_000)]


exc()
