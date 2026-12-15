def square_input():
    while True:
        num = yield
        yield num**2


gen = square_input()
next(gen)
print(gen.send(10))


def gen_id_2(input):
    id = input + 1
    while True:
        yield id
        id += 1


gen = gen_id_2(10)

for i in gen:
    print(i)
    if i > 255:
        # this is not equivalent of break, it is close the generator
        gen.close()

next(gen)


def gen_id_3():
    value = 1_00_000_000_000
    while True:
        yield f"@{value}"
        value += 1
