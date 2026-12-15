import re

print(re.search('\d{1,2}', 'Number'))
print(re.search('\d{1,2}', 'Number 0'))
print(re.search('\d{1,2}', 'Number 00'))
print(re.search('\d{1,2}', 'Number 99'))

print(re.search('\d{1,}', 'Number 0'))
print(re.search('\d{1,}', 'Number 01'))
print(re.search('\d{1,}', 'Number 012'))

print(re.search('^\d{0,3}$', '1'))
print(re.search('^\d{0,3}$', '1234'))

print(re.search('^\d{9}$', '123456789'))
print(re.search('^\d{9}$', '0123456789'))
