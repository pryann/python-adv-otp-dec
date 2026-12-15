# int, float, str, bool ,list, tuple, dict, date, time...


# def summa(a, b):
#     return a + b


def summa(a: int, b: int = 1) -> int:
    """
    This function sum  two integer.

    Args:
        a: The first int param.
        b: The second int param.

    Returns:
        The sum of the the numbers.
    """
    return a + b


print(summa("10", "10"))


def calc_items(nums: list[int], multiplier: float) -> list[int | float]:
    return [i * multiplier for i in nums]
