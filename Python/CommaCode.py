# function to write a list out as a string with commas and 'and', adaptable to any length of list
def writeList(spam):
    items = ""
    for i in range(len((spam))):
        if i < len(spam) -1 and i != 0:
            items += ", "
        elif i == len(spam) -1 and i != 0:
            items += " and "
        items += spam[i] 
    return(items)

# example list of values that can be drawn from
spamFull = ['apples', 'bananas', 'tofu', 'cats', 'dogs', 'turtles', 'pegeons', 'sushi', 'bunnies', 'chocolates']

# ask user to state number of items to be printed from list
while True:
    print('how many items would you like?')
    try:
        itemNumber = int(input())
    except:
        print('please type an integer')
        continue
    spam = spamFull[0:itemNumber]
    items = writeList(spam)
    print(items)