"""
iterate through list over a forloop creating a hash map for each ID
go through hashmap and create a list of three that is ordered from greatest to smallest and take top three results.
"""

# read input from text file and put into a list
# go through list and create a dictionary
# sort dictionary using sorted(dictName.items(), key=lambda x:x[1], reverse = True).
# gets the resultant tuplet from each dictionary entry and sorts by the second lement in the tuple which will be the frequency number of each id
# return the multiplicated first values of the first three sorted tuplets provided.

idDict = {}
with open("./Day1Input.txt", "r") as file:
    for line in file:
        id = int(line.strip())
        idDict[id] = idDict.get(id, 0) + 1
sortedDict = sorted(idDict.items(), key=lambda x:x[1], reverse=True)

print(sortedDict[len(sortedDict) - 3][0] * (sortedDict[len(sortedDict) - 2][0]) * (sortedDict[len(sortedDict) - 1][0]))