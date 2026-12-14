from functools import reduce


nums = list(range(1, 10))
doubled_list = list(map(lambda x: x * 2, nums))
#  simple situations: use comprehension
doubled_list = [i**2 for i in nums]

print(doubled_list)

even_nums = list(filter(lambda x: x % 2 == 0, nums))
# comprehension equivalent
even_nums = [i for i in nums if i % 2 == 0]
print(even_nums)

summa_nums = reduce(lambda a, b: a + b, nums)
print(summa_nums)
print(sum(nums))

#  get triplets, filter lower than 10,  mulitpliclation
#  fmt:  off
result = reduce(
  lambda a, b : a*b,
  (map(lambda a: a*3,  filter(lambda  a: a > 10, nums))),
  0
)
print(result)
