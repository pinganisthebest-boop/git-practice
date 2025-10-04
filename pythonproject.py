import sys
import random
from enum import Enum

class RPS(Enum):
    ROCK = 1
    PAPER = 2
    SCISSORS = 3



playermove = input("Enter..\n1 for ROCK\n2 for PAPER\n3 for SCISSORS\n\n")
player = int(playermove)

print("You chose" + str(RPS(player)).replace("RPS."," "))

computermove = random.choice("123")
computer = int(computermove)
print("Computer chose" + str(RPS(computer)).replace("RPS."," "))



if playermove == computermove:
 print("We are tied!")

elif (playermove == 1 and computermove == 3) or\
     (playermove == 2 and computermove == 1) or\
     (playermove == 3 and computermove == 2):
 print("You win!")
else: 
 print("You lose")


     
