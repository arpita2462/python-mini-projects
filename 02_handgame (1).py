# rock paper sissors game

import random
item_list=["rock","paper","scissor"]

player_choice = input("what do you want to choose 'rock,paper,scissor': ")
computer_choice = random.choice(item_list)
print("computer choice: ",computer_choice)

if player_choice == "rock":
    if computer_choice == "rock":
        print("tie")
    elif computer_choice == "paper":
        print("computer win")
    elif computer_choice == "scissor":
        print("you win")


if player_choice == "paper":
    if computer_choice == "paper":
        print("tie")
    elif computer_choice == "scissor":
        print("computer win")
    elif computer_choice == "rock":
        print("you win")


if player_choice == "scissor":
    if computer_choice == "scissor":
        print("tie")
    elif computer_choice == "rock":
        print("computer win")
    elif computer_choice == "paper":
        print("you win")

