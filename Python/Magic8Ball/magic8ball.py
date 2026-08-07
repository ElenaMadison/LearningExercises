import random

def getAnswer(answerNumber):            #defining function to convert number into string responses
    if answerNumber == 1:
        return "It is certain"
    elif answerNumber == 2:
        return "It is decidedly so"
    elif answerNumber == 3:
        return "Yes"
    elif answerNumber == 4:
        return "Reply hazy, try again"
    elif answerNumber == 5:
        return "Ask again later"
    elif answerNumber == 6:
        return "Concentrate and ask again"
    elif answerNumber == 7:
        return "My reply is no"
    elif answerNumber == 8:
        return "Outlook not so good"
    elif answerNumber == 9:
        return "Very doubtful"

r=random.randint(1,9)           #generating response. I would put this before defining the function
fortune = getAnswer(r)          #calling the function.  
print(fortune)                  #these three lines can all be shortened to:    print(getAnswer(random.randint(1,9)))