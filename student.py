#class-is a blueprint for creating objects
#objects-is an instance of a class
#object-attributes:what it has name, age,course
#method-what it can do
class Student:
#constructor
#its automatically called when creating
  def __init__(self,name,age,course):
    self.name=name
    self.age=age
    self.course=course
  def __str__(self):
     return f"name is {self.name} and age is {self.age} and course is {self.course}"
#a method that returns email
  def getemail(self):
    return f"{self.name} wamboijuliet@gmail.com"
#a method that display student name and course
  def display_info(self):
    return f"the student is {self.name} and they are learning {self.course}"

#creating an object
#objectname=classname(values)
student1=Student("joy","18","Fullstack")
#another object
student2=Student("jules","20","Cybersecurity")
print(student1)
print(student2)
student3=Student("phyl","21","MIT")
print(student3)
#calling the getmail
print(student1.getemail())
print(student2.getemail())
#calling the display info
print(student1.display_info())
print(student2.display_info())
