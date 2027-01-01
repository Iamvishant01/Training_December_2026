N = int(input("Enter a non-negative integer: "))
sum_of_digits = 0
while N > 0:
    sum_of_digits += N % 10
    N //= 10
print("The sum of digits is:", sum_of_digits)