#guess the number game with infinite number of guesses

import random

secretNumber=random.randint(1, 20)
guess=0
attemptNumber=0
print('I am thinking of a number between 1 and 20.')

while guess!=secretNumber:
    attemptNumber=attemptNumber+1
    print('Take a guess.')
    guess=int(input())
    
    if guess<secretNumber:
        print('Your guess is too low')
        
    elif guess>secretNumber:
        print('Your guess is too high')
        
print(f'Good job, you guessed my number in {attemptNumber} guesses')