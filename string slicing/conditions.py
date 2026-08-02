# Simple if-else:

name = input("Please enter your name in capital letters: ")

if (name == "ASHIR"):

  print("You can enter")

else:

  print("You are not invited")

#----------------------------------------------



# Elif or else-if statement:

color = input("Enter your colour of light: ")

if(color =="red"):
  print("Stop!!")

elif(color =="yellow"):
  print("Start your car")

elif(color =="green"):
  print("GO!!")

else:
  print("You have entered something wrong")



#----------------------------------------------


restuarant = (input("Is the restuarant open or closed: "))
chef = (input("Is the chef available or not: "))

if(restuarant == "open"):
  if(chef == "available"):
    print("You can order food")
  else:
    print("You can't order food")

print("You can just visit the restuarant")