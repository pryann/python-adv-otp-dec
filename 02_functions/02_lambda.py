# def increase_by_one(num):
#     return num + 1


import numbers


increase_by_one = lambda num: num + 1

print(increase_by_one(10))


def apply(nums, fn):
    # results = []
    # for n in nums:
    #     atomic_result = fn(n)
    #     results.append(atomic_result)
    # return results
    return [fn(n) for n in nums]


print(apply([1, 2, 3, 4, 5], lambda x: x**2))
