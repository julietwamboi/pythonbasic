#function with return keyword value
#function that adds two numbers and return the sum
def addtwonumbers(num1,num2):
    sum=num1+num2
    return sum
#calling the function and storing the returned value in a variable
result=addtwonumbers(10,20)
print("the sum is",result)
#way2
print(addtwonumbers(20,20))
#function that multiply two numbers
def multiplynumbers(num1,num2):
    return num1*num2
#calling the function
result=multiplynumbers(10,20)
print(f"the product is",result)
#function that determine even or odd number
def even_odd(x):
    if x%2==0:
       print(x,"is an even number")
    else:
        print(x,"is an odd number")
#calling it
type=even_odd(11)
type=even_odd(10)

#a function that prints about student name and course
def studentandcourse(student,course):
    print("student name is",student)
    print("course name is",course)
#calling it
studentandcourse("jules","full stalk")
#function that finds maximum of two numbers
def maximumtwonumbers(num1,num2):
    if num1>num2:
        return num1
    else:
        return num2
#caling it
maximumtwonumbers(10,20)
print("the maximum number is",maximumtwonumbers(10,20))



