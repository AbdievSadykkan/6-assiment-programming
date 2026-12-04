word = 'hello world'
vowels = 'aeiou'
consonants = 0
for char in word.lower():
  if char.isalpha() and char not in vowels:
    consonants += 1
print(consonants)
