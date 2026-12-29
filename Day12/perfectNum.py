print("--------------Find Perfect Number---------------")
num = int(input("Enter a number :"))
sum = 0
for i in range(1, num):
    if num % i == 0:
        sum += i
if sum == num:
    print("its a perfect number")
else :
    print("Non Perfect number")