import random

user_wins=0
computer_wins=0

options= ["rock" ,"paper", "scissor"]
while True:
    user_input= input("type your choice from ROCK/PAPER/SCISSOR or press q for quit ").lower()

    if user_input == "q":
        break

    if user_input not in options:
        continue

    random_pick= random.randint(0,2)
    #0: rock, 1: paper, 2: scissor

    computer_pick= options[random_pick]

    if user_input=="rock" and computer_pick=="scissor":
        print("you won")
        user_wins+=1
        continue

    elif user_input=="paper" and computer_pick=="rock":
        print("you won")
        user_wins+=1
        continue

    elif user_input=="scissor" and computer_pick=="paper":
        print("you won")
        user_wins+=1
        continue

    else:
        print("computer won!!")
        computer_wins+=1

print("you won ", user_wins  ," times")
print("computer wins", computer_wins  ," times")
print("Good Bye!!")


    



