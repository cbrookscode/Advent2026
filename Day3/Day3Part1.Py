"""
Prompt - The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.

A tree can be shared across multiple squares


Go through input, store valid point as a set to do o(1) lookups as we go along
"""

validPoints = set()
validPointsInRow = set()
count = 0

with open("./Day3Input.txt", "r") as file:
    for i, line in enumerate(file):
        for j, point in enumerate(line.strip()):
            if point == "#":
                validPoints.add((j, i))
                for point in validPointsInRow:
                    # check if there are any valid points found in existing row, if so then calculate square distance between points and use that to determine if valid points exist for top left and top right
                    dist = abs(j - point[0])
                    if dist <= i: # cant be valid if this isn't true because not enough space above
                        if (point[0], i - dist) in validPoints and (j, i - dist) in validPoints:
                            # valid square found
                            count +=1
                validPointsInRow.add((j,i))
        validPointsInRow = set() # clear row before proceeding to the next

print(count)

