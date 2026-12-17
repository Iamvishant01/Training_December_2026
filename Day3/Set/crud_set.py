#add , update , remove , discard , clear , delete , search element , join two sets 

#Initialize Set
set_1 = {10,20,30,40,50,60,70}
set_2 = {80 , 90 , 100 , 110 , 120 , 130 , 140 }

#Add
set_1.add(80)
print(set_1)

#Remove
set_1.remove(80)
print(set_1)

#discard
set_1.discard(80)
print(set_1)

#clear
# set_1.clear()
# print(set_1)

#delete set 3
set3 = {100 , 200 , 300 , 400 , 500}
del set3

#search element
if 10 in set_1:
    print("Element found")
else:
    print("Element Not Found")

#Join sets
set4 = set_1.union(set_2)
print(set4)

#update
set5 = {1000,2000,3000,4000}
set5.update({5000,6000,7000,8000})
print(set5)