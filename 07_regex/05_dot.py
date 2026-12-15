import re

# . any single character except newline
# ? zero or one
# + one or more
# * zero or more

text = 'abraka dabra'
pattern = 'abraka dabr.'
print(f'search {pattern} in {text}: {re.search(pattern, text)}')

pattern = 'abraka.dabra'
print(f'search {pattern} in {text}: {re.search(pattern, text)}')

text = 'abraka dabra.'
pattern = 'abraka dabra.'
print(f'search {pattern} in {text}: {re.search(pattern, text)}')

text = 'abraka dabraa'
pattern = 'abraka dabra.'
print(f'search {pattern} in {text}: {re.search(pattern, text)}')

text = 'abraka dabra.'
pattern = 'abraka dabra\.'
print(f'search {pattern} in {text}: {re.search(pattern, text)}')

text = 'Sentence one. Sentence two.'
pattern = '\.'
print(f'search {pattern} in {text}: {re.search(pattern, text)}')


# pattern = 'abraka dabra?'
# print(f'search {pattern} in {text}: {re.search(pattern, text)}')

# pattern = 'dabra+'
# print(f'search {pattern} in {text}: {re.search(pattern, text)}')

# pattern = 'dabra*'
# print(f'search {pattern} in {text}: {re.search(pattern, text)}')
