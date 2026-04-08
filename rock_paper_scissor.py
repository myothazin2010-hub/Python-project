import random

option =["paper", "rock","scissor"]

while True:
    user = input("Choose paper or rock or scissor : ")
    com = random.choice(option)

    if user == "paper" and com =="scissor" or user == "rock" and com == "paper" or user == "scissor" and com == "rock":
        print ("You lose!")
    elif com == "paper" and user =="scissor" or com == "rock" and user == "paper" or com == "scissor" and user == "rock":
        print ("You win!")
    else:
        print ("Draw")

    game_play = input ("Do you want to continue?  ")
    if game_play == "No":
        print (" See ya !")
        break

