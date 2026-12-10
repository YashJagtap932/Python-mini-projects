print("Welcome to my game")
playing = input("Do you want to play? ")
if playing != "yes":
    quit()

print("Okay! Let's play")
score = 0
answer = input("What does bb stand for? ")
if answer == "bhuvan bum":
    print("correct")
    score += 1
else:
    print("Incorrect")

answer = input("bencho's father? ")
if answer == "papa maa ki chu":
    print("correct")
    score += 1
else:
    print("Incorrect")

answer = input("titu mama's business? ")
if answer == "vasuli":
    print("correct")
    score += 1
else:
    print("Incorrect")

answer = input("bb' gf in dhindora? ")
if answer == "tara":
    print("correct")
    score += 1
else:
    print("Incorrect")

print("this is the end of the game ")
print("you got " + str(score) + " marks out of 4")
