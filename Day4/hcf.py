#Find Hcf of any number using for loop
number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number: "))

hcf = 1

for i in range(1, min(number1, number2) + 1):
    if number1 % i == 0 and number2 % i == 0:
        hcf = i

print("HCF of", number1, "and", number2, "is", hcf)