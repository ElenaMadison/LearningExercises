# Rock, Paper, Scissors game
# using a scoreboard class and a referee class

import random, sys

class Scoreboard:
    wins=0
    ties=0
    losses=0
    
    def printScore(self):
        print('%s Wins, %s Ties, %s Losses' % (self.wins, self.ties, self.losses))

class Referee:
    def __init__(self):
        self.score = Scoreboard()
    
    def compareMoves(self, playerNumber, computerNumber):
        if playerNumber == computerNumber:
            print('It is a TIE')
            self.score.ties+=1
        elif playerNumber == computerNumber+1 or playerNumber == computerNumber-2:
            print('You WIN')
            self.score.wins+=1
        else:
            print('You LOSE')
            self.score.losses+=1

def startNewGame ():
    print('NEW GAME')
    print ('ROCK, PAPER, SCISSORS:')
    ref = Referee()

    while True:
        ref.score.printScore()
        playerNumber = playerInput()
        computerNumber = computerInput()
        ref.compareMoves(playerNumber, computerNumber)
    
def playerInput():
    while True:
        print('------------------------------------------')
        print('Enter your move: (r)ock, (p)aper, (s)cissors, (n)ew game or (q)uit')
        playerMove=input()
        match playerMove:
            case 'r':
                print('ROCK versus...')
                return 1
            case 'p':
                print('PAPER versus...')
                return 2
            case 's':
                print('SCISSORS versus...')
                return 3
            case 'q':
                sys.exit()
            case 'n':
                startNewGame()
            case _:
                print('choose a valid answer')
                continue
        break

def computerInput():
    computerMove = random.randint(1,3)
    if computerMove == 1:
        print('ROCK')
    elif computerMove == 2:
        print('PAPER')
    elif computerMove == 3:
        print('SCISSORS')
    return computerMove
    



print ('WELCOME :3')
print ('version 3.2')
startNewGame()