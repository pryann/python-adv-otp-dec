def make_multiplier(factor):
    return lambda x: x * factor


def add_one(numbers):
    return [n + 1 for n in numbers]


def positives(numbers):
    return list(filter(lambda n: n > 0, numbers))


def total(*numbers):
    return sum(numbers)


def make_settings(**options):
    # base  = {"theme": "light", "language": "hu"}
    # base.update(options)
    # return base
    return {"theme": "light", "language": "hu", **options}


def log_call(func):
    def wrapper(*args, **kwargs):
        print("Call")
        return func(*args, **kwargs)

    return wrapper


@log_call
def add(a, b):
    return a + b
