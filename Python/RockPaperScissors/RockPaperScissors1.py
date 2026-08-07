# Rock, Paper, Scissors game
# using if/else to read player move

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
        if playerMove=='r':
            playerNumber=1
            print('ROCK versus...')
            break
        elif playerMove=='p':
            print('PAPER versus...')
            playerNumber=2
            break
        elif playerMove=='s':
            print('SCISSORS versus...')
            playerNumber=3
            break
        elif playerMove=='q':
            sys.exit()
        else:
            print('choose a valid answer')
            continue
    
    computerMove = random.randint(1,3)
    
    if computerMove == 1:
        print('ROCK')
    elif computerMove == 2:
        print('PAPER')
    elif computerMove == 3:
        print('SCISSORS')
    
    if playerNumber == computerMove:
        print('It is a TIE')
        ties=ties+1
    elif playerNumber == computerMove+1 or playerNumber == computerMove-2:
        print('You WIN')
        wins=wins+1
    elif playerNumber == computerMove-1 or playerNumber == computerMove+2:
        print('You LOSE')
        losses=losses+1