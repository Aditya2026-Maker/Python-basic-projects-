import random

max_possible= input("Type your number= ")

if max_possible.isdigit():
    max_possible = int(max_possible)
    if max_possible<=0:
        print("enter the number again ")
        quit()

else:
    print("enter the number again ")
    quit()

random_number= random.randrange(0, max_possible)
total_guess=0

while True:
    total_guess+=1
    guessed_number= input("Type your number= ")

    if guessed_number.isdigit():
        guessed_number = int(guessed_number)

    else:
        print("enter the number again ")
        quit()

    if guessed_number == random_number:
        print("You guessed correct!!")
        break

    else:
        print("Oops you guessed wrong")

print("you guess in ", total_guess  ," guess")
