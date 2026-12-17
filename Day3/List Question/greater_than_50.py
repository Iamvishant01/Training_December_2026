#Q. store all numbers greater than 50 in a list
num_list = [10, 20, 30, 40, 50, 60, 70, 80]
greater_than_50 = []

for num in num_list:
    if num > 50:
        greater_than_50.append(num)

print(greater_than_50)