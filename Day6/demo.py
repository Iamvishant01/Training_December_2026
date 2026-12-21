class Demo:
    Name = "Ram"
    age = 22

    def m1(self):
        print("Non arguments")
    def m2(self, a, b):
        print(a,b)
d = Demo()
print(d.Name)
print(d.age)
d.m1()
d.m2(10,20)