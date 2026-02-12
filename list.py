#list-a collection of items stored in one variable
#list are ordered,changeable and allow duplicates
students=["jules","mary","lewis","lucy","joy"]
print(students)
print(type(students))
mynum=[39,80,76,78,45,67]
print(mynum)
print(type(mynum))
#list constructor
mycourses=list(("html","css","python","boostrap"))
print(mycourses)
print(type(mycourses))
#access list item
print(students[1])
print(mycourses[2])
print(mycourses[-1])
#list methods len(),insert(),remove()
#len()
print(len(students))
print(len(mycourses))
#append()- adds an item to the end
students.append("jules")
print(students)
#removes()-removes an item
students.remove("lewis")
print(students)
#insert()-adds item at given index
students.insert(1,"kevin")
print(students)
#pop(),sort()



