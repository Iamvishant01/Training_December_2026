#Take list as a input from user and print using function
def list_arg(list):
    print(list)
list = []
n = int(input("Enter the number of elements in list: "))
for i in range(n):
    element = int(input("Enter element: "))
    list.append(element)    
list_arg(list)