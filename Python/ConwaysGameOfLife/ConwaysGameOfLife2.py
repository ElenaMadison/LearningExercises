# Conway's Game of Life
# using a list and for loop to count living neighbours

import random, time, copy

# editable options
livingChar = "0"        # representation of living cell
deadChar = "-"          # representation of dead cell
survivalMin = 2         # number of living adjacent celles required for an a living cell to survive the next turn. defualt = 2
survivalMax = 3         # number of living adjacent celles required for an a living cell to survive the next turn. defualt = 3
birth = 3               # number of living adjacent celles required for a dead cell to become alive the next turn. defualt = 3
width = 80              # number of columns
height = 20             # number of rows
speed = 10              # frequency of game refresh, equals 1 divided by this number

#initialise grid with random cells
gridNew = []
for x in range (width):
    row = []
    for y in range (height):
        row.append(random.choice([deadChar, livingChar]))
    gridNew.append(row)

# main loop
# create copy of grid to read while writing new values onto original grid
while True:                     
    print("\n")
    gridCurrent = copy.deepcopy(gridNew)
    for y in range (height):
        for x in range (width):
            print(gridCurrent[x][y], end ="")
        print()

    for x in range (width):
        for y in range (height):
            left = (x - 1) % width
            right = (x + 1) % width
            above = (y - 1) % height
            below = (y + 1) % height

            livingNeighbours = 0                        # count living neighbours
            neighbours = [(left, above), (x, above), (right, above),\
                          (left, y),                 (right, y),\
                          (left, below), (x, below), (right, below)]
            for neighbour in neighbours:
                if gridCurrent[neighbour[0]][neighbour[1]] == livingChar:
                    livingNeighbours += 1    

            # update cells to new state
            if gridCurrent[x][y] == livingChar and (livingNeighbours >= survivalMin and \
                                                    livingNeighbours <= survivalMax):
                gridNew[x][y] = livingChar
            elif gridCurrent[x][y] == deadChar and (livingNeighbours == birth):
                gridNew[x][y] = livingChar
            else: 
                gridNew[x][y] = deadChar
            
            #print(f"{x},{y} livingNeighgbours:{livingNeighbours}, girdCurrent:{gridCurrent[x][y]}, gridNew:{gridNew[x][y]}")

    time.sleep(1 / speed)