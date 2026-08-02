# endswith() method returns True if the string ends with the specified value, otherwise False.

str = "i am a string"

print(str.endswith("ing")) # Output: True

print(str.endswith("gn")) # Output: False



#---------------------------------------------------


# Capitalize() method returns a copy of the string with its first character capitalized and the rest lowercased.

str2 = "hello world"

print(str2.capitalize()) # Output: "Hello world"

# Now when u print the original string the changes will not apply

print(str2) # Output: "hello world"

# To overcome this we can assign the changes to the original string variable.

str2 = str2.capitalize()

print(str2) # Output: "Hello world"

#---------------------------------------------------


# Replace() method returns a copy of the string where all occurrences of a specified value are replaced with another specified value.

str3 = "Upper roller Lower roller"

print(str3.replace("l","r")) # Output: "Upper roRrer Rower roRrer"


str4 = "I am studying javascript"

print(str4.replace("javascript", "python")) # Output: "I am studying python"


#----------------------------------------------------


#find() method returns the index of searched string. If the string is not found, it returns -1.


str5 = "I am a string"

print(str5.find("r")) # Output: 10

str6 = "I am a string"

print(str6.find("string")) # Output: 7

print(str6.find("python")) # Output: -1

#----------------------------------------------------

# count() helps to count how many times a specified value occurs in a string.

str7 = "I am a string"

print(str7.count("a")) # Output: 2

str8 = "I am from lahore and i am from pakistan"

print(str8.count("from")) # Output: 2
