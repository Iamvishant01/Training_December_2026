from itertools import count


str = "Welcome to Day 3 of Python"
str1 = "easy123"
str2 = "easy@123"
print(str)
#Start index
print(str[0])
#Starting from last
print(str[-1])
#Whole sentence in upper case
print(str.upper())
#Whole sentence in lower case
print(str.lower())
#checks if string is lower ?
print(str.islower())
#checks if string is upper ?
print(str.isupper())
#getting index for split via letter
print(str[str.index("P"):])
#check if it end with ?
print(str.endswith("n"))
#check is it start with ?
print(str.startswith("W"))
#get index of word
print(str.index("Welcome"))
#checks does string contains alphabets and numbers 
print(str1.isalnum())
print(str2.isalnum())
#check does string is empty 
print(str.isspace())
#do Upper to lower and vice-versa casing
print(str.swapcase())
#Replace word
print(str.replace("Python","New Python 3"))
#split elements to list , list in compulsory
mylist = str.split()
print(mylist)
#split whole sentence in single list
mylist2 = str.split("*")
print(mylist2)
#Replace a character
print(str1.replace("e","E"))
#Count no occurences  in string
print(str.count("Py"))
#Center
print(str.center(70))