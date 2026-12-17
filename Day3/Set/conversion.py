#set to list 
set_1 = {10,20,30,40,50,60,70}
list_1 = list(set_1)
print(list_1)

#Set to String
string_1 = str(set_1)
print(string_1)

#String to set
string_2 = "{'a','b','c','d','e'}"
set_2 = set(string_2)

#Set to dictionary
print(dict.fromkeys(set_1))

#set to tuple
tuple_1 = tuple(set_1)
print(tuple_1)