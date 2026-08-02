# Write a name as input and find the length of the name. 

name = input("Enter your name: ")

print("Length of your name is:",len(name))

#----------------------------------------------


# Write a program to find the occurrence of "$" in a string.

str = "I am a symbol $ in a string $"

print(str.count("$")) # Output: 2


#-----------------------------------------------

# Grade the students based on their marks

marks = int(input("Enter the marks: "))

if(marks >= 90 and marks <=100):
  Grade = "A"

elif(marks >= 80 and marks <90):
  Grade = "B"

elif(marks >= 70 and marks < 80):
  Grade = "C"

elif(marks >= 60 and marks < 70):
  Grade = "D"

elif(marks >= 50 and marks < 60):
  Grade = "E"

elif(marks < 50):
  Grade = "Fail"

else:
  print("You have entered something wrong")

print("Your Grade is ---> ",Grade)
