import re

text = 'abraka dabra'

print('search starts with "ra": ', re.search('^ra', text))
print('match: starts with "ra": ', re.match('ra', text))
print('search starts with "ab": ', re.search('^ab', text))
print('match: starts with "ab": ', re.match('ab', text))
print('search ends with "ra": ', re.search('ra$', text))

print('perfect match: "abraka dabra" ', re.search('^abraka dabra$', text))

print('perfect match: "This is abraka dabra." ',
      re.search('abraka dabra', 'This is abraka dabra.'))
