#super/parent class
class Animal:
    def __init__(self,name):
        self.name = name
    def speak(self):
        return f"hello"
    def parentmethod(self):
        return f"hello from parent method"
#child or subclass
class Dog(Animal):
    def childmethod(self):
        return f"hello from child method"
    def speak(self):
        return f" bark bark"
#add cat child class
class Cat(Animal):
    def catmethod(self):
        return f"hello from cat method"
    def purr(self):
        return f"meow meow"

#create an object
mydog=Dog("Chawchaw")
print(mydog.name)
# calling a method from superclass
print(mydog.parentmethod())
#overides the parent speak method
print(mydog.speak())
#calling a method inside dog class
print(mydog.childmethod())
#create  a cat object
mycat=Cat("Yuri")
print(mycat.name)
print(mycat.catmethod())
print(mycat.purr())
#create an employee class
#method-annual salary.. salary *12
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary 

    def annual_salary(self):
        return self.salary * 12

emp1 = Employee("John", 5000)
print("Employee Name:", emp1.name)
print("Annual Salary:", emp1.annual_salary())






