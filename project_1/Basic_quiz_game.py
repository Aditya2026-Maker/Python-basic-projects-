print("Welcome to the quiz! ")

playing = input("Do you want to play the quiz?")

if playing.lower() != "yes":
    quit()

print("OKAY!! Lets play")

score=0

answer= input("what does cpu stands fot?")
if answer.lower() == "central processing unit":
    print("correct!!")
    score+=1
else:
    print("Incorrect!")

answer= input("what does gpu stands fot?")
if answer.lower() == "graphics processing unit":
    print("correct!!")
    score+=1
else:
    print("Incorrect!")

answer= input("what does ram stands fot?")
if answer.lower() == "random accsess memory":
    print("correct!!")
    score+=1
else:
    print("Incorrect!")

answer= input("what does psu stands fot?")
if answer.lower() == "power supply unit":
    print("correct!!")
    score+=1
else:
    print("Incorrect!")

print("you got " + str(score) + " correct answer")