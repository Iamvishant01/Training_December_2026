#Q. Divide the list into two equal sized lists.
num_list = [1, 2, 3, 4, 5, 6, 7, 8]
mid = len(num_list) // 2
list1 = num_list[:mid]
list2 = num_list[mid:]
print("List 1:", list1)
print("List 2:", list2)