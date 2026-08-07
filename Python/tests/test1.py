import random, sys

print("press r to generate a random number between 0 and 100")
while True:
    control = input()
    if control == "r":
        randomNumber = random.randint(0, 100)
        print("number is %s" % (randomNumber))
    elif control == "p":
        break
    elif control == "q":
        sys.exit()
