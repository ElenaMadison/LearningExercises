#guess the number game with 6 guesses allowed

import random

secretNumber=random.randint(1, 20)
guess=0
attemptNumber=0
print('I am thinking of a number between 1 and 20.')

for attemptNumber in range(1, 7):
    print('Take a guess.')
    try:
        guess=int(input())
    except:
        print('input invalid')
        continue
    
    if guess<secretNumber:
        print('Your guess is too low')
    elif guess>secretNumber:
        print('Your guess is too high')
    else:
        break

if guess==secretNumber:
    print(f'Good job, you guessed my number in {attemptNumber} guesses')
else:
    print(f'Nope, the number I was thinking of was {secretNumber}')