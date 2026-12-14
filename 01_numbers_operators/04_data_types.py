import array as arr
from collections import Counter

companies = {"apple", "microsoft", "google", "facebook"}
companies.add("nvidia")
print(companies)

frozen_companies = frozenset(companies)

nums = arr.array("i", [1, 2, 3, 4, 5])
print(nums)
print(nums.itemsize)

inventory = Counter()
inventory.update({"xp": 2000, "gold": 120, "gem": 4})
print(inventory)
inventory.update({"gold": 200, "gem": -1, "artifact": 2})
print(inventory)
