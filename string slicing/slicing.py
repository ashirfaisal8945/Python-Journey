# -------------String Slicing-------------

#Syntax: string[start:end:step]

a = "Ashir"

print(a[0:4]) # Output: "Ashi"

print(a[0:len(a)]) # Output: "Ashir"

#If u want to reachto the last index just skip the last index and it will automatically reach to the last index

b = "Ashir"
print(b[0:]) # Output: "Ashir"


# --------------Negative Slicing---------------

c = "Ashir"
print(c[-4:-1]) # Output: "shi"

# A S H I R
# -5 -4 -3 -2 -1

# In negative slicing the index starts with -1 from the last index and goes to the left side of the string.

# In slicing positive or negative the start index should be less than the end index otherwise it will return an empty string.