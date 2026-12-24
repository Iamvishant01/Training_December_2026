#--------------strings-------------
strr = "Easy software"
print(strr.casefold())
str1="easy software"
print(strr.capitalize())
print(strr.center(70))
print(strr.endswith(str1))
print(strr.find("software"))
print(strr.isalpha())
print(strr.isalnum())
print(strr.count("software"))
print(strr.replace("software","programming"))
print(strr.split("*"))
print(strr.swapcase())
print(strr.title())
print(str1.upper())
print(str1.lower())
print(str1.strip())
print(str1.islower())
print(str1.isupper())
print(str1.isnumeric())



# ----------lists-----------
print("LISTS")
fruits = ["apple", "banana", "cherry"]
print(fruits)

print(len(fruits))

print(fruits[0])

print(list(reversed(fruits)))
print(fruits)

print(fruits.append("orange"))
print(fruits)

print(fruits.remove("apple"))
print(fruits)

print(fruits.pop())
print(fruits)

vegetables = ["carrot", "broccoli", "spinach"]
fruits.extend(vegetables)
print(fruits)

print(fruits.append(vegetables))
print(fruits)

fruits[0]="apple"
print(fruits)

fruits.insert(1,"kiwi")
print(fruits)

fruits.reverse()
print(fruits)

fruits.__delitem__(1)
print(fruits)

print(fruits.count("broccoli"))




#---------questions to solve on list----------

#find the sum and arithematic avg of all numbers in a given list 10 20 30 40 50

list1=[10,20,30,40,50]

print("List given:", list1)
sum = sum(list1)
print("Sum:", sum)

average = sum / len(list1)
print("Average:", average)


#identify the largest and smallest number in the list

list2 = [20,540,34,101,22,500]

print("List 2:", list2)
print("Largest number:", max(list2))
print("Smallest number:", min(list2))


#reverse the element of list using python slicing

list3=[1,2,3,4,5]
print("List 3:", list3)
print("Reversed List using slicing:", list3[::-1])

#extract unique values from a list while ignoring duplicates

list4=[1,2,3,4,5,1,2,3]
print("List 4:", list4)
print("Unique values:", list(set(list4)))

#find the second largest integer in a list without fully sorting it

list5=[20,50,10,70,55,33]
print("List 5:", list5)


# count how many even and odd integers are sorted inside the list

list6=[1,2,3,4,5,6,7,8,9]
even_count = len([num for num in list6 if num % 2 == 0])
odd_count = len([num for num in list6 if num % 2 != 0])
print("Even count:", even_count)
print("Odd count:", odd_count)

#store all numbers greater tha 50 in a separate target list from the given list
list7=[10,20,30,40,50,60,70,80]
target_list = [num for num in list7 if num > 50]
print("Target list:", target_list)


#break a flat list into smaller lists of a specified sized n
def chunk_list(items, n):
    if n <= 0:
        return []
    return [items[i:i + n] for i in range(0, len(items), n)]

numbers = [1, 2, 3, 4, 5, 6, 7]
n = 3

print(chunk_list(numbers, n))


#check given list is empty or  not

list8 = []
if not list8:
    print("List is empty")



#-------Questions on string-----

#reverse string and reverse the order of words in sentence string without reversing the letters
str2 = "Hello World"
reversed_str = str2[::-1]
print("Reversed string:", reversed_str)
reversed_words = " ".join(str2.split()[::-1])
print("Reversed word order:", reversed_words)

#check whether string is palindrom or not
str3 = "madam"
if str3 == str3[::-1]:
    print(f"{str3} is a palindrome")

#convert first character of word in sentence into uppercase "welcome to python programming"
str4 = "welcome to python programming"
capitalized_str = str4.title()
print("Capitalized string:", capitalized_str)

#convert a list of characters into strings
list3 = ['H', 'e', 'l', 'l', 'o']
string1 = ''.join(list3)

#find the largest length word in a sentence 
str5="Python is a programming language"
words = str5.split()
largest_word = max(words, key=len)
print("Largest word:", largest_word)

#check if a string exists inside a list
str6 = "python"
list_of_strings = ["hello", "world", "python", "programming"]
if str6 in list_of_strings:
    print(f"'{str6}' exists in the list")




#-----------Set operations-------

# check length, add, update, remove, discard, deleted set, clear, search particular element, union

set1 = {1, 2, 3, 4, 5}
print("Set 1:", set1)
print("Length of set1:", len(set1))
set1.add(6)
print("Set after add:", set1)

set1.update({7, 8})
print("Set after updating:", set1)

set1.remove(3)
print("Set after removing :", set1)

set1.discard(4)
print("Set after discarding:", set1)

print("find 5 in given set :", 5 in set1)

set1.clear()
del(set1)

# Union of two sets

set1 = {1, 2, 3, 4, 5}
set2 = {5, 6, 7, 8, 9}
print("Set 1:", set1)
print("Set 2:", set2)
print("Union of set1 and set2:", set1.union(set2))

# convert set into list 

set3 = {10, 20, 30, 40, 50}
print("Set 3:", set3)
New_list = list(set3)
print("Set to list:", New_list)

# convert set into string

New_string= str(set3)
print("set to string:", New_string)

# string into set

str1= "I'm a student of DYP college"
print("Given string:", str1)
print("string to set", set(str1))

# set into dictionary 

print("set to dict:", dict.fromkeys(set3))

# set to tuple, tuple into set

tuple1 = (1, 2, 3, 4, 5)
print("set to tuple:", tuple(set3))
print("tuple to set:", set(tuple1))



#-----------Tuple Operations------------

#check length

tuple1 = (1, 2, 3, 4, 5)
print("length:", len(tuple1))


#access value of tuple using loop

print("access value from tuple:", tuple1[3])

#add tuples using + operator

tuple2 = (6, 7, 8)
print("Union of tuples using + operator:", tuple1 + tuple2)

#print range in tuple
print(range(len(tuple1)))

# get max value from tuple
print("Max value:", max(tuple1))

# get min from tuple
print("Min value:", min(tuple1))

#convert list into tuple
listt = [10, 20, 30, 40, 50]
print("list to tuple", tuple(listt))

#checkk if given element is present or not in tuple
print("check if present or not", 3 in tuple1)




#-------------Dictionary Operations------------

dict1 = {"name": "Akanksha", "age": 20, "city": "pune"}
print("dictionary:", dict1)

dict1.update({"age": 21})
print("updated:", dict1)
print("get name:", dict1.get("name"))
print(dict1.keys())
print(dict1.values())
print(dict1.popitem())
dict1.update({"city":"Pune"})
print("updated:", dict1)
print("pop city:", dict1.pop("city"))

# Nested dictionary
student = {"name": "akanksha", "rollno": 13254, "college": {"college":"DYP", "branch": "CE"}}
print("nested dictionary:", student)
dict1.clear()
del(dict1)