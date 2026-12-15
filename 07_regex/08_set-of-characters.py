import re

print(re.search("\+36[2379]0", "+3610"))
print(re.search("\+36[2379]0", "+3620"))
print(re.search("\+36[2379]0", "+3630"))
print(re.search("\+36[2379]0", "+3670"))
print(re.search("\+36[2379]0", "+3690"))

print(re.search("\+36[0-9]0", "+3610"))

# is contains a lowercase char?
print(re.search("[a-z]", "john doe"))
# are all characters lowercase?
print(re.search("^[a-z]$", "john doe"))
