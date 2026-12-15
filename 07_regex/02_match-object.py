import re

text = 'abraka dabra'
pattern = 'ra'

match = re.search(pattern, text)
print('string: ', match.string)
print('group: ', match.group())
print('span: ', match.span())

start, end = match.span()
substring = text[0:end]
print(substring)
