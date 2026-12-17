#Q. Reverse the order of words in a string without reversing the letters of the words
str = input("Enter a string: ")
words = str.split()
reversed_words = ' '.join(reversed(words))
print(reversed_words)