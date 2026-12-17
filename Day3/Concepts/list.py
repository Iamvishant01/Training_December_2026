#initialize City
City = ['India ', 'America' , 'London' , 'Canada' ,'paris' , 'Japan' , 'Korea']
#find length
print("Length of list : ",len(City))
#find type
print(type(City))
#Insert via  fucntion
City.insert(0,"New York")
print(City)
#Insert via append
City.append("Hongkong")
print(City)
#reverse
City.reverse()
print(City)

#Remove an item by value
City.remove("Canada")
print(City)

#Delete an item by index
del City[0]
print(City)

#Clear all items from the list
City.clear()
print(City)