# prompt 
# Starting at a red waypoint, what distance would the rearranged program cause the robot to travel?
# go through instructions and count all instances of each character present. then can count from there
# # of character instances - 1 times 6 (for r's dont minus 1), then add the distnace for the next char set from the current character set, and then do the same # of char instances - 1 times 6

ogSequence = "roygbv"
countSequence = "rvbgyo"
instanceDict = {"r":0, "o":0, "y":0, "g":0, "b":0, "v":0}
distance = 0
skippedAmt = 0

with open("./Day2Input.txt", "r") as file:
    instructions = file.read()

for nextChar in instructions:
    instanceDict[nextChar] += 1

for char in countSequence:
    if char == "r":
        distance += instanceDict["r"] * 6
    else:
        if instanceDict[char] > 0:
            distance += 5 - skippedAmt
            distance += (instanceDict[char] - 1) * 6
            skippedAmt = 0
        else:
            skippedAmt += 1

print(distance)