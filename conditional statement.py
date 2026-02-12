#conditional statements
#"""
#if statement-- specifies a block of code to be executed if a given command
#if condition:
    #block of code to be executed if condition is true
#"""
from operator import truediv

m=10
if m>=20:
    print(f"{m} is less than 20")
#if...else
"""
if condition:
    block or code to be executed if condition is true
else:
    block or code to be executed if condition is false
"""
age=12
if age>=18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")
#get user input and check if they are eligible to drive
user_age=int(input("enter your age"))
if user_age>=18:
    print("you can drive")
else:
    print("you cannot drive")
#a program that ask user to enter a number
#and checks if number is even or odd evennumber%2==0
num=int(input("enter a number"))
if num%2==0:
    print(f"{num} is even")
else:
    print(f"{num} is an odd number")
#a program that asks user for two numbers
#and checks the greater of the two numbers
#a program that asks user for number and checks if its
#positive, negative or zero
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

if num1 > num2:
    print("The greater number is:", num1)
elif num2 > num1:
    print("The greater number is:", num2)
else:
    print("Both numbers are equal.")

num = float(input("\nEnter a number to check its sign: "))

if num > 0:
    print("The number is positive.")
elif num < 0:
    print("The number is negative.")
else:
    print("The number is zero.")