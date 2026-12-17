#Q. Find the second largest number in the list without sorting the list
num_list = [10, 20, 30, 40, 50, 60, 70, 80]
largest = max(num_list)
second_largest = max(num for num in num_list if num != largest)

print("Largest:", largest)
print("Second Largest:", second_largest)