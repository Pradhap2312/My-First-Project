# 1. EXCEPTION HANDLING
print("\n===== 1. EXCEPTION HANDLING =====")

try:
    a = 10
    b = 0
    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

finally:
    print("Exception Handling Completed.")


# 2. MODULES
print("\n===== 2. MODULES =====")

import math
import random

print("Square Root:", math.sqrt(25))
print("Factorial:", math.factorial(5))
print("Random Number:", random.randint(1, 100))


# 3. ABSTRACTION
print("\n===== 3. ABSTRACTION =====")

from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):

    def sound(self):
        print("Dog barks")

dog = Dog()
dog.sound()


# 4. OOP - CLASSES AND OBJECTS
print("\n===== 4. CLASSES AND OBJECTS =====")

class Student:

    def display(self):
        print("Welcome to Python OOP!")

student1 = Student()
student1.display()


# 5. OOP - CONSTRUCTOR AND SELF
print("\n===== 5. CONSTRUCTOR AND SELF =====")

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)

emp1 = Employee("Pradhap", 25000)
emp1.display()


# 6. ITERATORS
print("\n===== 6. ITERATORS =====")

numbers = [10, 20, 30, 40, 50]

my_iterator = iter(numbers)

print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))


# 7. GENERATORS
print("\n===== 7. GENERATORS =====")

def generate_numbers():
    yield 10
    yield 20
    yield 30
    yield 40
    yield 50

for value in generate_numbers():
    print(value)


# 8. DECORATORS
print("\n===== 8. DECORATORS =====")

def my_decorator(function):

    def wrapper():
        print("Before Function Execution")
        function()
        print("After Function Execution")

    return wrapper

@my_decorator
def welcome():
    print("Welcome to Python Programming!")

welcome()


print("\n===== DAY 3 COMPLETED =====")
