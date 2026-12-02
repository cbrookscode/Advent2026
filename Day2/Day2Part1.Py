# prompt 
# Starting at a red waypoint, what distance would the program cause the robot to travel?
# go through instructions with each character in instructions specifying next character in sequence to go to. count the distance travelled and accumulate the total

sequence = "roygbv"
indexDict = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
currentChar = "r"
distance = 0

with open("./Day2Input.txt", "r") as file:
    instructions = file.read()


for nextChar in instructions:
    if nextChar is currentChar:
        distance += 6
    else:
        newDist = indexDict[nextChar] - indexDict[currentChar]
        if newDist < 0:
            distance += 6 - abs(newDist)
        else:
            distance += newDist
    currentChar = nextChar

print(distance)
