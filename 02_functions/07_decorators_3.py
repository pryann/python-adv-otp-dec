def apply_discount(discount_percent):
    def decorator(fn):
        def wrapper(*args, **kwargs):
            return fn(*args, **kwargs) * (1 - discount_percent / 100)

        return wrapper

    return decorator


def apply_vat(vat_percent):
    def decorator(fn):
        def wrapper(*args, **kwargs):
            return fn(*args, **kwargs) * (1 + vat_percent / 100)

        return wrapper

    return decorator


@apply_discount(10)
@apply_vat(27)
def summa(items):
    return sum(i["quantity"] * i["price"] for i in items)


items = [
    {"name": "item 1", "quantity": 20, "price": 4.5},
    {"name": "item 2", "quantity": 200, "price": 45},
    {"name": "item 3", "quantity": 120, "price": 450},
    {"name": "item 4", "quantity": 2, "price": 4500},
]

print(summa(items))
