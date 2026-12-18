#Function without parameter without return
def add():
    x = 10
    y = 20
    z = x + y
    print("Function without parameter without return , Add: ",z)
add()
#Function without parameter with return
def add():
    x = 10
    y = 20
    return x + y
print("Function without parameter with return",add())

#Function with parameter with return
def add(a,b):
    z = a+b
    return z
print("Function with parameter with return , Addition of 2 , 3 :",add(2,3))

#Function with parameter without return
def add(a,b):
    z = a + b 
    print(z)
print("Function with parameter without return" )
add(10,20)

#Passing list argument to function
list = [1,2,3,4,5]
def list_arg(list):
    print(list)
list_arg(list)