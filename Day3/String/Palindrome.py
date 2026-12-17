#Q. Check whether the given string is palindrome or not
str = input("Enter a string: ")
rev_str = str[::-1]
if str == rev_str:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")