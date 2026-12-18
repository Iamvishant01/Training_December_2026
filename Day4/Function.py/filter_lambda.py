limit = int(input("Enter the limit of numbers: "))
num = []
for i in range(limit):
    number = int(input("Enter number: "))
    num.append(number)
even_numbers = list(filter(lambda x: x % 2 == 0, num))
print("Even numbers in the list are: ", even_numbers)