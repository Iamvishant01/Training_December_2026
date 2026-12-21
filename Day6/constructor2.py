class Test:
    name = None
    age = None

    def __init__(self,n,a):
        self.name = n 
        self.age = a

    def display_user(self):
        print("\n***************** User Info ***************** \n")
        print("\nName :",self.name)
        print("Age :",self.age)
        print("\n******************* End ********************* \n")

while True:
    print("\n----------------------\nEnter Choice : (1,2,3)\n1. Add user \n2. Display \n3. Exit \n-----------------------")
    choice = int(input("Your choice :"))
    match(choice):
        case 1:
            n = input("\nEnter Name:")
            a = int(input("Enter age :"))
            t = Test(n,a)
            print("\n-----------------User Added Succesfull --------------\n")

        case 2:
            print("\n")
            t = Test(n,a)
            t.display_user()
        case 3 :
            print("\n-----------------Logout------------------\n")
            break