#dictionary-stores data in key value pairs
students={
    "name": "jules",
    "age": 18,
    "city": "Nairobi",
}
print(students)
print(type(students))
#accessing the values
print(students["name"])
print(students["city"])
#change value
students["city"] = "Kisumu"
print(students)
#adding key:values
students["course"] = "Python"
print(students)
#print all keys .keys()
print(students.keys())
#all values values()
print(students.values())
#items()-returns key value pair
print(students.items())
#loop through the keys

#loop through all values
for y in students.values():
    print(y)

#loop through all key and values
for x,y in students.items():
    print(x,":",y)

