# String Concatenation
print("----------Concatenation of String----------")
str1 = "I am from"
str2 = " Pune"
str3 = str1 + str2
print(str3+" , and the Length of string including blank spaces is " , len(str3))

# String Slicing
print("\n----------String Slicig----------")
name = "Vishant"
sliced = name[0:4]
print("Origanl : ",name+"\nSliced : ",sliced)

print("\n-----> Negetive String Slicing")
sliced2 = name[-7:-3]
print("Orignal : ",name + "\nSliced: ", sliced2)



# Change first and last letters using indexing

New_Name = "Vishant"
new_first_letter = "a"
new_last_letter = "a"
print("\n----------Change first and last letter using indexing----------")
print("Original Name : ", New_Name)
print("New First Letter : ", new_first_letter)
print("New Last Letter : ", new_last_letter)
new_name = new_first_letter + New_Name[1:-1] + new_last_letter
print("New Name : ", new_name)

#Split String at Four and Swap the parts
string4 = "Vishant"
print("\n----------Split String at Four and Swap the parts----------")
split_point = 4
part1 = string4[:split_point]
part2 = string4[split_point:]
swapped = part2 + part1
print("Original String : ", string4)
print("Swapped String : ", swapped)

#Create a String from first two and last two letters
string5 = "Vishant"
print("\n----------Create a String from first two and last two letters----------")
first_two = string5[:2]
last_two = string5[-2:]
created_string = first_two + last_two
print("Original String : ", string5)
print("Created String : ", created_string)

# Grade system of marks using if alse elif condition
print("\n----------Grade system of marks using if alse elif condition-------------")
marks = 95
if marks > 90:
    grade = "A"
    print(grade)
elif marks > 60:
    grade = "B"
    print(grade)
elif marks > 30:
    grade="C"
    print(grade)
else:
    print("Apka Balak Fail Hua .... !")

# Entered number is positive -v or 0
print("\n---------------Entered number is positive -v or 0------------------")
num = int(input("Enter a Number :"))
if num > 0:
    print("Number is Positive")
elif num < 0:
    print("Number is Negetive")
elif num == 0 :
    print("Number is Zero")
else:
    print("Chukicha number Takla .....")

#Traffic Light System using if else condition
print("\n---------------Traffic Light System using if else condition------------------")
def traffic_light(color):
    color = color.strip().lower()

    if color == "red":
        return "Stop"
    elif color == "yellow":
        return "Get ready"
    elif color == "green":
        return "Go"
    else:
        return "Invalid color. Please use red, yellow, or green."


# Change the color to "red", "yellow", or "green" to see its instruction.
color = input("Enter Color :")
print(traffic_light(color))


# Classify a character as a vowel, consonant, digit, or special character.
print("\n---------------Classify a character as a vowel, consonant, digit, or special character------------------")
character = input("Enter a char:").strip()

if len(character) != 1:
    print("Please enter exactly one character.")
elif character.lower() in "aeiou":
    print("Vowel")
elif character.isalpha():
    print("Consonant")
elif character.isdigit():
    print("Digit")
else:
    print("Special character")

# Simple calculator for addition, subtraction, multiplication, and division.
print("\n---------------Simple Calculator------------------")
num1 = float(input("Enter the first number: "))
operator = input("Enter an operator (+, -, *, /): ").strip()
num2 = float(input("Enter the second number: "))

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 == 0:
        print("Cannot divide by zero.")
        result = None
    else:
        result = num1 / num2
else:
    print("Invalid operator. Use +, -, *, or /.")
    result = None

if result is not None:
    print("Result:", result)

# Check a username and password to determine whether login is successful.
print("\n---------------Check a username and password to determine whether login is successful------------------")
username = input("Enter username: ").strip()
password = input("Enter password: ").strip()

if username == "admin":
    if password == "1234":
        print("Login successful")
    else:
        print("Invalid password")
else:
    print("Invalid username")

# Check whether someone can watch a movie based on age and ticket ownership.
print("\n---------------Check whether someone can watch a movie based on age and ticket ownership------------------")
age = int(input("Enter Your Age :"))
if age > 18:
    has_ticket = input("Do You have ticket ? (Y or N) : ").strip().lower()
    if has_ticket in ("yes", "y"):
        print("You can watch the movie.")
    else:
        print("You need a ticket to watch the movie.")
else:
    print("You must be above 18 to watch the movie.")

# Extract the username, company, and domain using string slicing.
print("\n---------------Extract the username, company, and domain using string slicing------------------")
email = "john@gmail.com"

at_position = email.index("@")
dot_position = email.rindex(".")

username = email[:at_position]
company = email[at_position + 1:dot_position]
domain = email[dot_position + 1:]

print("Username:", username)
print("Company:", company)
print("Domain:", domain)