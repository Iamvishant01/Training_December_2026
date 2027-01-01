#array with duplicates
arr = [6, 1, 1, 2, 2, 3, 4]
#using for loop check is the current element in array has another one occurence in array if yes remove it and if not move to next and print the new array
unique_arr = []
for value in arr:
    if value not in unique_arr:
        unique_arr.append(value)
print(unique_arr)