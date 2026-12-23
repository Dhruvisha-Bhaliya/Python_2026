# -*- coding: utf-8 -*-
"""
Created on Mon Oct 19 21:55:58 2026

@author: DELL
"""

# Simple python function

def add(a,b):
    return a + b

result = add(6,5)
print(result)


# parameter vs arguments

def greet(name): # name = parameter
    print("Hello:", name)
    
greet("Dhruvi")  # "Dhruvi" = argument


# Difference between return and print 

def square1(n):
    print(n * n)

def square2(n):
    return(n * n)

a = square1(5)
b = square2(5)

print(a)
print(b)


# Default Arguments

def greet(name,message="Hello"):
    return f"{message}, {name}!"

print(greet("Dhruvi"))
print(greet("Dhruvi","Welcome"))

# Arguments vs keywords

def add(a,b):
    return a + b

print(add(5,6))


# for many inputs we can use * before args where *args = tuple

def add_numbers(*args):
    print(args)
    return sum(args)

print(add_numbers(10,20))
print(add_numbers(10,20,30,40,50))

# **kwargs = dictionary

def student_details(**kwargs):
    print(kwargs)
  
student_details(
    name="Dhruvi",
    age=21,
    course="python",
    city="Rajkot"
)

# *args and **kwargs both for reusable functions

def student_report(name,*marks,city="Rajkot",**details):
    print("Name:",name)
    print("Marks:",marks)
    print("City:",city)
    print("Details:",details)
    
student_report(
    "Dhruvi",
    85,90,78,
    city="Surat",
    course="Python"
)

def square(n):
    return n*n

print(square(5))

square = lambda n: n * n
print(square(5))

add = lambda a, b:a + b
print(add(10,20))


students = [
    {"name":"Asha","marks":85},
    {"name":"Ravi","marks":92},
    {"name":"Neha","marks":78}
]

result = sorted(
    students,
    key=lambda student: student["marks"],
    reverse=True
)

print(result)

# Comprehensions

squares = []

for n in range(1,6):
    squares.append(n ** 2)
    
print(squares)


squares = [n ** 2 for n in range(1,6)]
print(squares)

even_numbers = [
    n for n in range(1,11)
    if n % 2 == 0
  ]

print(even_numbers)


sqaurs = {n: n**2 for n in range(1,6)}

print(sqaurs)

# Set Comprehension

numbers = [1,2,2,3,3,4]
unique_squares = {n**2 for n in numbers}
print(unique_squares)

# Exception Handling

try:
    number = int(input("Enter a number: "))
    print(100 / number)

except ValueError:
    print("Please enter a valid number.")

except ZeroDivisionError:
    print("You cannot divide by zero.")
    
finally:
    print("Program Finised")
    
# Own Exception 

def withdraw(balance,amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if amount > balance:
        raise ValueError("Insifficient balance")
        
    return balance - amount

print(withdraw(1000, 200))

