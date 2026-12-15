import re

text = 'abraka dabra'
pattern = 'xy|ab'
match = re.search(pattern, text)
print(match)

print(re.search('(xy|ab)(cd|ra)', text))
print(re.search('(xy|ab)(cd|ra)', 'abcxyc'))
