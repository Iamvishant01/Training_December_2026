#name of the variable = value of the variable
name = str(input("Enter your name: "))
age = int(input("Enter your age: "))
print("Memory location of name:", hex(id(name)))
print("Memory location of age:", hex(id(age)))
if age < 0:
    print("Age cannot be negative.")
else:
    print("\nCandidate Name :", name)
    print("Your age is:", age)