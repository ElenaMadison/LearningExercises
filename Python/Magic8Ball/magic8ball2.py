import random

getAnswer = [
            "It is certain", 
            "It is decidedly so", 
            "Yes",
            "Reply hazy, try again",
            "Ask again later", 
            "Concentrate and ask again", 
            "My reply is no", 
            "Outlook not so good", 
            "Very doubtful" ]

print("press 8 to shake the Magic 8 Ball")
while True:
    if input() == "8":
        print(getAnswer[random.randint(0,len(getAnswer) -1)])