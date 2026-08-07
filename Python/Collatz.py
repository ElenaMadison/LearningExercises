
def collatz(number):
    while number != 1:
        if (number % 2 ) == 0:          # if number is even
            number = number // 2
        elif (number % 2) == 1:         # if number is odd
            number = number * 3 + 1
        print(number)

while True:
    print("type a number")
    try:
        number = int(input())
        break
    except:
        print("number must be an integer")
        
    

collatz(number)