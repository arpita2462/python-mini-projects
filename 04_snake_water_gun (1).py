print("Welcome to snake water gun game")

import random
comp = random.choice([1, -1, 0])

dictstr = input("Enter your choice: ")
youdict = {'s':1, 'w':-1, 'g':0}
reversedict = {1:'s', -1:'w', 0:'g'}

you = youdict[dictstr]

print(f"Your choice {reversedict[you]}\nComputer choice {reversedict[comp]}")
if you == comp:
    print("It's a tie!")

else:
    if you == 1 and comp == -1:
        print("You lose!")
    elif you == -1 and comp == 1:
        print("You win!")
    elif you == 0 and comp == -1:
        print("You win!")
    elif you == -1 and comp == 0:
        print("You lose!")
    elif you == 0 and comp == 1:
        print("You lose!")
    elif you == 1 and comp == 0:
        print("You win!")

