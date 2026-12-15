import re

# \w matches any alphanumeric word character
# sorthand: [a-zA-Z0-9_]
# Word characters are uppercase and lowercase letters, digits, and the underscore(_)

print(re.search('w', 'word'))
print(re.search('^\w*$', 'lowercase'))
print(re.search('^\W*$', '#*!'))

print(re.search('^\d*$', '123'))
print(re.search('^\D*$', 'abc'))

print(re.search('^\s*$', '\n\t'))
print(re.search('^\S*$', 'abc'))

print(re.search('^\\S', 'S\hhh'))
