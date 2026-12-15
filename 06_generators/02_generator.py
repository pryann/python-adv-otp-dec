def generate_id():
    yield 1
    yield 2
    yield 3


id_gen = generate_id()
# print(next(id_gen))
# print(next(id_gen))

for i in id_gen:
    print(i)

# THIS IS NOT TUPLE COMPREHENSION!!!
# THIS IS A GENERATOR EXPRESSION
id_gen_2 = (i for i in range(1, 10))
print(type(id_gen_2), id_gen_2)
print(next(id_gen_2))
print(next(id_gen_2))
print(next(id_gen_2))

id_gen_2 = (i for i in range(1, 10))
