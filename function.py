#function- perform a specific task
# def functionname():
     #block of code
  #creating a function
def greet():
    print("Hello good morning")
#calling the function
greet()
greet()
#another function
def demo():
    print("This is a python function")
#calling the function
demo()
#function with parameters
def greetings(first_name):
    print("Hello ",first_name)
#calling the function
greetings("Mary")
greetings("John")
#function with multiple parameters
def chrome(name, age=18):
    print(f"Hello {name} you are {age} years old")
#calling the function
chrome(name="John",age=18)
chrome(name="Mary",age=23)
chrome("luke")
chrome("cate")
#function that calculates are of a rectangle
def areaofrectangle(L,w):
    area=L*w
    print(f"Area of Rectangle with length {L} and width{w} is {area}")
#calling the function
areaofrectangle(L=10,w=5)
areaofrectangle(L=10,w=20)
#function that calculates area of a circle
def areaofacircle(r):
    area=r*r
    print(f"Area of a circle with radius {r} is {area}")
#calling the function
areaofacircle(r=10)
areaofacircle(r=20)