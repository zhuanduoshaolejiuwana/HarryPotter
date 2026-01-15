# Write code below 💖

Gryffindor = 0
Hufflepuff = 0
Slytherin = 0
Ravenclaw = 0
# set the values for each variables first 

print("Q1) Do you like Dawn or Dusk:1) Dawn 2) Dusk")
print ("    1)Dawn")
print ("    2) Dusk")

answer = int(input("enter your answer(1-2): "))

if answer == 1: 
  Ravenclaw = Ravenclaw + 1 
  Gryffindor = Gryffindor + 1
elif answer == 2:
  Hufflepuff = Hufflepuff + 1
  Slytherin == Slytherin + 1
else:
  print("Wrong input")

#Question 2
print("==========")
print("Q2) When I'm dead, I want peoiple to remember me as:")
print("    1) The Good")
print("    2) The Great")
print("    3) The Wise")
print("    4) The Bold")

answer = int(input("Enter your answer (1-4):"))

if answer == 1:
  Hufflepuff = Hufflepuff + 2
elif answer == 2:
  Slytherin == Slytherin + 2
elif answer == 3:
  Ravenclaw == Ravenclaw + 2
elif answer == 4: 
  Gryffindor == Gryffindor + 2
else: 
  print("Wrong Inputs")

#Question 3
print("==========")
print("Q3) Which kind of instrument most pleases your ear?")
print("    1) The violin")
print("    2) The trumpet")
print("    3) The piano")
print("    4) The drumv")

answer = int(input("Enter your answer (1-4):"))

if answer == 1:
  Slytherin = Slytherin + 4
elif answer == 2:
  Hufflepuff = Hufflepuff + 4
elif answer == 3:
  Ravenclaw = Ravenclaw + 4
elif answer == 4:
  Gryffindor =  Gryffindor + 4
else:
  print("Wrong input")

#result
print("Score:")
print("Gryffindor:",Gryffindor)
print("Hufflepuff:", Hufflepuff)
print("Ravenclaw:", Ravenclaw )
print("Slytherin:", Slytherin)

#House selection
print("==========")
if Gryffindor>=Hufflepuff and Gryffindor>=Ravenclaw and Gryffindor>=Slytherin:
  print ("House Selection: Gryffindor!!")
elif Hufflepuff>=Gryffindor and Hufflepuff>=Ravenclaw and Hufflepuff>=Slytherin:
  print ("House Selection: Hufflepuff!!")
elif Ravenclaw>=Gryffindor and Ravenclaw>=Hufflepuff and Ravenclaw>=Slytherin:
  print ("House Selection: Ravenclaw!!")
else:
  print("House Selection: Slytherin!!")




