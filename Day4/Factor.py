# Factor using for loop
num = int(input("Enter number:"))
print("\nUsing For Loop :\n")
for i in range(1, num + 1):
    if num % i == 0:
        print(i)