instruments = ["guitar", 
               "bass", 
               "drums", 
               "microphone", 
               "piano"
               ]

print("enter things to add to instruments list")

while True:
    print("instruments in list are currently: ")
    print(instruments)
    instruments.append(input())