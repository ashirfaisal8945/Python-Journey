print("Hello")
print("Myself Ashir.","I am 22 years old" )
print(2000)
print(2000+26)

# Variables

name = "Ashir"
age = 22

print("My name is", name, "and i am ", age, "years old.")

age2 = age
print(age2)

print(type(name))
print(type(age))

location = "Lahore"
is_student = True
married = None

print(is_student)
print(married)

# None is used if you have not assigned any value to a variable. It is used to represent the absence of a value.

# Python is a case sensitive language. It means that it treats uppercase and lowercase characters differently. For example, the variable name and Name are two different variables.



a = 2
b = 3
sum = a + b
print(sum)


# I am a single line comment

"""
I am a multi-line comment.
"""


a = 10
b = 20

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)
print(a**b) # a power b 


print(a>b)
print(a==b)
print(a!=b)
print(a>=b)
print(a<=b)



# Type Conversion:

x = 20
y = 30.5

sum = x + y # 20.00 + 30.50 = 50.50

print(sum)

# Type casting:
# It is a process of converting one data type into another data type. In Python, we can convert data types using built-in functions like int(), float(), str(), etc.

a = int(10.5) # float to int
b = float(10) # int to float
c = str(10) # int to str
d = str(10.5) # float to str
# e = int("ashir")
# f = float("ashir")

print(a)
print(b)
print(c)
# print(d)
# print(e) # This will give an error because "ashir" is not a number and cannot be converted to int.

# print(f) # This will give an error because "ashir" is not a number and cannot be converted to float.

# print(type(e))


name = input("Enter your name: ")
print("Welcome", name)



# Take two numbers and print their sum.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
sum = a + b
print(sum)


# Write a program to input side of a square and print its area.

side = int(input("Enter the side of square: "))

area = side * side

print(area)


# Take two floating point numbers and find their average

_1st = float(input("Enter first number: "))
_2nd = float(input("Enter second number: "))

average = (_1st + _2nd) / 2
print(average)


# Take two numbers and check whether first number is greater than equal to second number or not.

z1 = int(input("Enter first number: "))
z2 = int(input("Enter second number: "))
result = z1 >= z2
print(result)

