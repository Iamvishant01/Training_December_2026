# Initialized list of numbers
num = []
limit = int(input("Enter the limit of numbers: "))
for i in range(limit):
    number = int(input("Enter number: "))
    num.append(number)
#Function to filter even numbers from the list
def even(x):
    if x % 2 == 0:
        return x%2 == 0
#filtering even numbers from the list using filter() function    
even_numbers = list(filter(even,num))
print("Even numbers in the list are: ",even_numbers)