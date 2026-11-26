# Q06

tblWords = [["apple", "banana"],
              ["wrist", "leg"],
              ["blue", "yellow"],
              ["speaker", "keyboard"],
              ["lavender", "tulip"],
              ["pencil", "chalk"],
              ["apartment", "house"],
              ["bottom", "top"],
              ["snow", "fog"],
              ["beach", "mountain"],
              ["newspaper", "book"]]


# ----------------------------------------------
# Write your code below this line
length = len(tblWords)
for i in range(length):
    if tblWords[i][1] > tblWords[i][0]:
        tblWords[i] = [tblWords[i][0], tblWords[i][1]]

    print(i+1, tblWords[i][0], tblWords[i][1])

    if len(tblWords[i][0]) > len(tblWords[i][1]):
        print(tblWords[i][0])
    else:
        print(tblWords[i][1])