import re

text = 'abraka dabra'
print(text.find('ra'))

print('search: ', re.search('ra', text))
print('Found' if re.search('ra', text) else 'Not found')
print('search ignorecase: ', re.search('RA', text, flags=re.IGNORECASE))

pattern = re.compile('RA', flags=re.IGNORECASE)
print('compile: ', re.search(pattern, text))


print('findall: ', re.findall('ra', text))
print('findall ignorecase: ', re.findall('RA', text, re.I))
