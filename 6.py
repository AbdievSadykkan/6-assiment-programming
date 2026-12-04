text = 'abc123de45'
for char in text:
  if not char.isdigit():
    print(char, end='')
