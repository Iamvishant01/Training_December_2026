class MyClass:
    name = None
    age = None
    address = None

    def userInfo(self,n,a,add):#Local variables = Parameters
        self.name = n
        self.age = a 
        self.address = add

    def display_user(self):
        print("\n********** User Info ***************")
        print("\nUser Name : ",self.name)
        print("Age : ",self.age)
        print("Address : ",self.address)
        print("\n************ End *****************\n")

M = MyClass()
M.userInfo("Vishant",23,"Banglore")
M.display_user()
