# function: first class citizen


def log_error(message):
    print("ERROR:", message)


# assign to a variable
logging_fn = log_error

logging_fn("error message")


#  can create inside an other function
def outer_fn(text):
    msg = text.upper()

    def inner_fn():
        print(msg)

    inner_fn()


outer_fn("text")


# can  be a return value
# higher order function
# closure
def make_incrementor(n):
    def incrementor(x):
        return x + n

    return incrementor


inc = make_incrementor(10)
print(inc(10))
print(inc(100))


# callback
def math_cb(a, b, fn):
    return fn(a, b) ** 2


def summa(a, b):
    return a + b


def subtract(a, b):
    return a - b


print(math_cb(10, 10, summa))
print(math_cb(10, 20, subtract))

#  better
# def math_cb(fn, *args, **kwargs):
#     return fn(*args, **kwargs) ** 2
