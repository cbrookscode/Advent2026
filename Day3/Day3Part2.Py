"""
Prompt - The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.

A tree can be shared across multiple squares


Go through input, store valid point as a set to do o(1) lookups as we go along
"""

validPoints = set()
count = 0

with open("./Day3Input.txt", "r") as file:
    for row, line in enumerate(file):
        for col, char in enumerate(line.strip()):
            if char == "#":
                for point in validPoints: # check non rotated squares
                    if point[1] == row:
                        dist = abs(col - point[0])
                        if (point[0], row - dist) in validPoints and (col, row - dist) in validPoints:
                            count +=1
                    else: # check rotated squares
                        if point[0] < col and point[1] < row : # check for left point
                            rotatedVector = (-(point[1] - row), (point[0] - col))
                            thirdPoint = ((point[0] + rotatedVector[0]), (point[1] + rotatedVector[1]))
                            fourthPoint = ((col + rotatedVector[0]), (row + rotatedVector[1]))
                            if thirdPoint in validPoints and fourthPoint in validPoints:
                                count += 1
                validPoints.add((col, row))

print(count)
