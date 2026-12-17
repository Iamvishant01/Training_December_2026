Tuple = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
Tuple2 = (11, 12, 13, 14, 15)

#Q. Find length of the tuple
print(len(Tuple))

#Q. Acces values from the tuple
print(Tuple[0])  # Access first value
print(Tuple[-1])  # Access last value
for i in Tuple:
    print(i)  # Access all values

#Q. Combine two tuples
Combined_Tuple = Tuple + Tuple2
print(Combined_Tuple)

#Q. Find the maximum and minimum values in the tuple
print(max(Tuple))
print(min(Tuple))

#Q. list to tuple and tuple to list
my_list = [1, 2, 3, 4, 5]
my_tuple = tuple(my_list)  # Convert list to tuple
print(my_tuple)

# Convert tuple to list
my_new_list = list(my_tuple)
print(my_new_list)

#Q. check existence of an element in the tuple
element = 5
if element in Tuple:
    print(f"{element} exists in the tuple.")
else:
    print(f"{element} does not exist in the tuple.")