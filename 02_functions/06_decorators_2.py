def basic_decorator(fn):
    def wrapper(*args, **kwargs):
        print("start wrapper")
        fn(*args, **kwargs)
        print("end wrapper")

    return wrapper


@basic_decorator
def say_hi(name, age):
    print(f"Hi {name}, U are {age} years old")


say_hi("Bill", age=70)
