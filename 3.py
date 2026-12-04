word = 'hello world'
vowels = 'aeiou'
vowels_counter = 0
for char in word.lower():
  if char.isalpha() and char in vowels:
    vowels_counter += 1
print(vowels_counter)
