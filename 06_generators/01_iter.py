name = "John  Doe"
str_iter = iter(name)

print(next(str_iter))
print(next(str_iter))

for i in str_iter:
    print(i)

# StopIteration
# print(next(str_iter))
