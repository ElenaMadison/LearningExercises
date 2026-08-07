# Rock, Paper, Scissors game
# using functions to compartmentalise game stages

import random, sys

def startNewGame ():
    wins=0
    ties=0
    losses=0
    print('NEW GAME')
    print ('ROCK, PAPER, SCISSORS:')
    
    while True:
        print('%s Wins, %s Ties, %s Losses' % (wins, ties, losses))
        playerNumber = playerInput()
        computerNumber = computerInput()
        wins, ties, losses = compareMoves(playerNumber, computerNumber, wins, ties, losses)
    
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
    

def compareMoves(playerNumber, computerNumber, wins, ties, losses):
    if playerNumber == computerNumber:
        print('It is a TIE')
        ties+=1
    elif playerNumber == computerNumber+1 or playerNumber == computerNumber-2:
        print('You WIN')
        wins+=1
    else:
        print('You LOSE')
        losses+=1
    return (wins, ties, losses)

print ('WELCOME :3')
startNewGame()