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
Max1 = 0
Max1Key = 0 
Max2 = 0
Max2Key = 0 
Max3 = 0
Max3Key = 0 

with open("./Day1Input.txt", "r") as file:
    for line in file:
        id = int(line.strip())
        idDict[id] = idDict.get(id, 0) + 1
        if idDict[id] >= Max1:
            Max3, Max3Key = Max2, Max2Key
            Max2, Max2Key = Max1, Max1Key
            Max1, Max1Key = idDict[id], id
        elif idDict[id] >= Max2:
            Max3, Max3Key = Max2, Max2Key
            Max2, Max2Key = idDict[id], id
        elif idDict[id] >= Max3:
            Max3, Max3Key = idDict[id], id
print(Max1Key * Max2Key * Max3Key)