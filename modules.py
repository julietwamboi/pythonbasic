#a module is a python file that ca contain functions that we can reuse
#built-in modules
import math as m
import random
import datetime
print(m.sqrt(25))
print(m.pi)
print(m.pow(2,3))
print(m.ceil(3.5))
print(random.randint(1,20))
#today date and time
print(datetime.datetime.now())
today = datetime.datetime.today()
print(today.year)
print(today.month)
print(today.day)
