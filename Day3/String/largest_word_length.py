#Q. find the largest word in string and its length
str = input("Enter a string: ")
words = str.split()
largest_word = max(words, key=len)
print(f"The largest word is '{largest_word}' with a length of {len(largest_word)}.")