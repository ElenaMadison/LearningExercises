# Rock, Paper, Scissors game
# using match case to read player move

import random, sys
print ('ROCK, PAPER, SCISSORS:')
wins=0
ties=0
losses=0
while True:
    print('%s Wins, %s Ties, %s Losses' % (wins, ties, losses))
    
    while True:
        print('Enter your move: (r)ock (p)aper (s)cissors or (q)uit')
        playerMove=input()
        match playerMove:
            case 'r':
                playerNumber=1
                print('ROCK versus...')
            case 'p':
                playerNumber=2
                print('PAPER versus...')
            case 's':
                playerNumber=3
                print('SCISSORS versus...')
            case 'q':
                sys.exit()
            case _:
                print('choose a valid answer')
                continue
        break
    
    computerMove = random.randint(1,3)
    
    if computerMove == 1:
        print('ROCK')
    elif computerMove == 2:
        print('PAPER')
    elif computerMove == 3:
        print('SCISSORS')
    
    if playerNumber == computerMove:
        print('It is a TIE')
        ties+=1
    elif playerNumber == computerMove+1 or playerNumber == computerMove-2:
        print('You WIN')
        wins+=1
    else:
        print('You LOSE')
        losses+=1