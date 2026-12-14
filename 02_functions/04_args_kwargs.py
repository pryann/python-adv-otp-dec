# open("text.txt", "r", encoding="UTF-8", newline="")


def log_args(*args):
    print(args, type(args))


log_args("Hi", "Szia", "Csáó")


def log_kwargs(**kwargs):
    print(kwargs, type(kwargs))


log_kwargs(name="Bubu", age=8, race="Bear")


def generate_filter_query(**filters):
    q = "SELECT * FROM products WHERE "
    for k, v in filters.items():
        q += f"{k}='{v}' AND "
    return q[:-5]


print(generate_filter_query(color="red", size="XS", material="cotton"))

user = {"name": "John Doe", "age": 40, "job": "teacher"}
print(user.items())


def calculate_total_price(*items, **options):
    total = sum(i["price"] * i["quantity"] for i in items)
    if "vat" in options:
        total *= 1 + options["vat"] / 100
    if "discount" in options:
        total *= 1 - options["discount"] / 100
    return round(total, 2)


print(
    calculate_total_price(
        {"name": "item 1", "quantity": 20, "price": 4.5},
        {"name": "item 2", "quantity": 200, "price": 45},
        {"name": "item 3", "quantity": 120, "price": 450},
        {"name": "item 4", "quantity": 2, "price": 4500},
        vat=27,
        discount=10,
    )
)

# {"name": "item 1", "quantity": 20, "price": 450}
