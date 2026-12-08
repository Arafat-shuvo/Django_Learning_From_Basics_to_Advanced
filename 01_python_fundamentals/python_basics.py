"""
01. Python Fundamentals
Covers: basics, variables, conditions, loops, functions, OOP, modules, exceptions.
"""
import math  # Modules and Packages: using a standard library module

# ---- Variables and Data Types ----
name = "Arafat"            # str
age = 22                   # int
height = 5.7               # float
is_student = True          # bool
skills = ["Python", "Django"]          # list
profile = {"name": name, "age": age}   # dict
print(type(name), type(age), type(height), type(is_student))

# ---- Conditional Statements ----
if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teenager")
else:
    print("Child")

# ---- Loops ----
for skill in skills:
    print("Skill:", skill)

count = 0
while count < 3:
    print("Count:", count)
    count += 1

# ---- Functions ----
def square(n):
    """Return the square of n."""
    return n * n

print("Square of 5:", square(5))
print("Square root of 16:", math.sqrt(16))

# ---- Object-Oriented Programming ----
class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

    def introduce(self):
        return f"I am {self.name}, roll {self.roll}"

class GraduateStudent(Student):  # Inheritance
    def introduce(self):
        return super().introduce() + " (Graduate)"

print(Student("Rahim", 1).introduce())
print(GraduateStudent("Karim", 2).introduce())

# ---- Exception Handling ----
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print("Error:", e)
finally:
    print("Done")
