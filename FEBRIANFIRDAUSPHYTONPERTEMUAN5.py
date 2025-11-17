data = ["V", "P", "K", "U", "E", "L", "N", "C", "F", "A", "S", "R", "D", "I", "Y", "H",]
joinedDATA = " " . join(data)
wordLength = 4
word = ""

for i in range(wordLength):
    letterIndex = 4 * i + 1
    word += data[letterIndex]

print("Base data     : ", joinedData)
print("Hidden word   : ", word)