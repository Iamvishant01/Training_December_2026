# Table of any number using for loop

num = int(input("Enter number for table : "))
print("\nUsing For Loop :\n")
for i in range(1,11):
    print(i*num)

print("\nUsing While Loop :\n")
i = 1
while i <= 10:
    print(i*num)
    i += 1  