'''Snake , water and gun  is a variable of the 
children's game "rock-paper-scissors" where players use hand gestures to represent a snake, water, or a gun. 
The gun beats the snake, the water beats the 
gun , and the snake beats the water.write a python program to create a snake water gun game in python using if-else
statements. do not create any fancy GUI.
use proper functions to check for win''' 


import random # random is a module  

def check_win(user, computer):
    if user == computer:
        return "Tie"

    # Snake = s, Water = w, Gun = g
    if (user == '1' and computer == 'w'):
        return "You Win"
    elif (user == '2' and computer == 'g'):
        return "You Win"
    elif (user == '3' and computer == 's'):
        return "You Win"
    else:
        return "Computer Wins"

# Main Program
print("Snake Water Gun Game")
print("Enter 1 for Snake, 2 for Water, 3 for Gun")

user = input("Your choice: ").lower()

choices = ['1', '2', '3']
computer = random.choice(choices)

print("Computer chose:", computer)

result = check_win(user, computer)
print(result)