#============================================Assignment============================================
#==========================Digital drive assignment Rock paper scissors =============================
print ("Welcome to Rock Paper Scissirs")
import random 
Choises = ["rock","paper","scissors"]
Computer = random.choice(Choises)
Human = input("Enter rock, paper, scissirs:"). lower()
print("Computer Chose:",Computer)

if Human == Computer:
    print("Draw")

elif Human == "rock" and Computer == "sissers":
    print("winner winner chiken diner")

elif Human == "paper" and Computer == "rock":
    print("winner winner chiken diner")

elif Human == "scissirs" and Computer == "paper":
    print("winner winner chiken diner")

elif Human in Choises:
    print("Computer Wins")

else:
    print("Invalid Input")
