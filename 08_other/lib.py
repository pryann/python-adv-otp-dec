from multiprocessing import Value


def summa(a, b):
    return a + b


def subtract(a, b):
    return a - b


def divide(x, y):
    if y == 0:
        raise ValueError("Can not divide by zero")
    return x / y
