import re

# . any single character except newline
# ? zero or one
# + one or more
# * zero or more


text = '0670'
pattern = '06 ?70'
print(f'search {pattern} in {text}: {re.search(pattern, text)}')

text = '06 70'
pattern = '06 ?70'
print(f'search {pattern} in {text}: {re.search(pattern, text)}')

text = '06  70'
pattern = '06 ?70'
print(f'search {pattern} in {text}: {re.search(pattern, text)}')

print('---------------------------------------------------------------')


text = '0670'
pattern = '06 +70'
print(f'search {pattern} in {text}: {re.search(pattern, text)}')

text = '06 70'
pattern = '06 +70'
print(f'search {pattern} in {text}: {re.search(pattern, text)}')

text = '06  70'
pattern = '06 *70'
print(f'search {pattern} in {text}: {re.search(pattern, text)}')

print('---------------------------------------------------------------')


text = '0670'
pattern = '06 *70'
print(f'search {pattern} in {text}: {re.search(pattern, text)}')

text = '06 70'
pattern = '06 *70'
print(f'search {pattern} in {text}: {re.search(pattern, text)}')

text = '06  70'
pattern = '06 *70'
print(f'search {pattern} in {text}: {re.search(pattern, text)}')
