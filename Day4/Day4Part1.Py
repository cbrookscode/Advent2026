from collections import defaultdict

"""
Prompt - shortest possible sequence to provide that will get repeated to repeat the barcode that has to contain the non ? characters within it

group each modulo remainder using a dictionary. that dictionary cannot contain two or more unique characters. If they did then it would mean they would share the same space in the sequence.
The modulo operator allows you to see where logically each character would fall. It is the (index of the character in the barcode % tested sequence length). If you find multiple unique characters (? dont count as a conflict) then you proceed
to the next high sequence length.
"""

"""



"""

barcode = []
count = 0

with open("./Day4Input.txt", "r") as file:
    for line in file: # go through each line to get the barcode
        for char in line.strip(): # load individual barcode chars into an array
            barcode.append(char)


        for testSequence in range(1, len(barcode) + 1): # lowest sequence loop

            moduloDict = defaultdict(set)
            found = True

            for index in range(0, len(barcode)): # index loop for each lowest sequence test

                character = barcode[index]
                if character == "?":
                        continue
                key = index % testSequence
                if key in moduloDict and character not in moduloDict[key]: # differ char found
                    found = False
                    break
                else:
                    moduloDict[key].add(character)
            if found:
                count += testSequence
                break



        barcode = [] # clear for next barcode


print(count)

