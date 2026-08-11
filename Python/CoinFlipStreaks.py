# calculates the number of streaks of 6 when simmulating 100 coin flips, done 10,000 times to find the average

import random

# funtion to generate a list of 100 coin flips
def generateFlips ():
    result = ""
    for i in range(100):
        result += random.choice(["H", "T"])
    return result

# function to calculate number of streaks of 6
def countStreaks (result):
    sixCount = 0
    for i in range(100-5): 
        sixSegment = result[i:(i+6)]
        if sixSegment == "HHHHHH" or sixSegment == "TTTTTT":
            sixCount += 1
    # print("sixCount = " + sixCount)
    return sixCount

sixCount = 0
sixCountTotal = 0
sixCountList = []
sixlessGames = 0

# run 10,000 games, calculate average number of six streaks per game
for i in range(10000):
    result = generateFlips()
    sixCount = countStreaks(result)
    sixCountList.append(sixCount)
    sixCountTotal += sixCount
print("average number of six streaks in a game = " + str(sixCountTotal/10000))

# determine number of games with at least one six streak
for i in range(len(sixCountList)):
    if sixCountList[i] == 0:
        sixlessGames += 1
print("percentage of games that have at least one six streak = " + str((10000-sixlessGames)/100) + "%")