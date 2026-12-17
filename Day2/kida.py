#Armstrong Number
# print("------------Armstrong Number------------")
# number = int(input("Enter a number: "))
# digits = str(number)
# power = len(digits)
# total = sum(int(digit) ** power for digit in digits)
# if total == number:
#     print(f"{number} is an Armstrong number")
# else:
#     print(f"{number} is not an Armstrong number")


#reverse Number
# print("\n------------Reverse Number------------")
# a = int(input("Enter a number : "))
# rev=0
# while a > 0:
#     current = a % 10
#     rev=current+rev*10
#     a = a // 10
# print("Reversed number:", rev)


# Count number of characters in a string
# print("\n------------Count number of characters in a string------------")
# a = input("Enter a name : ")
# i=0
# cnt={}
# while i < len(a):
#     temp=a[i]
    
#     if temp in cnt:
#         cnt[temp]=cnt[temp]+1
#     else: cnt.update({temp:1})
#     i=i+1
# print(cnt)