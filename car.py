#car=color,model,engine,make
class car:
    def __init__(self,brand,engine,color):
        self.brand = brand
        self.engine = engine
        self.color = color
    # returns a readable string when you print the object
    def __str__(self):
        return f"{self.brand} {self.engine} {self.color}"


    def display_info(self):
        return f"the car is {self.brand} in {self.color} with an engine of {self.engine}"
#creating an object
car1 = car("mercedes","3000","black")
#another object
car2 = car("Audi","9000","white")
#accessing the object attribute
print(car1.brand)
print(car1.engine)
print(car1.color)
print(car2.brand)
print(car2.engine)
print(car2.color)
#calling the display info
print(car1.display_info())
print(car2.display_info())
print(car2)
