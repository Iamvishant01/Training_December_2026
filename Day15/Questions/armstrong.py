N = int(input("Enter an integer: "))
#find length of the number
length = len(str(N))
#split given number into digits using tuple
digits = tuple(int(d) for d in str(N))
#calculate sum of digits raised to the power of length  
sum_of_powers = sum(d ** length for d in digits)
print(f"Sum of digits raised to the power of {length}: {sum_of_powers}")
if N == sum_of_powers:
    print("Its a ArmStrong Number")
else : 
    print("Its not a Armstrong Number")