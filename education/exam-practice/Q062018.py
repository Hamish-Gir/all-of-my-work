theArtists = [["Andy", "Warhol", 1928],
              ["Pablo", "Picasso", 1881],
              ["Salvador", "Dali", 1904],
              ["Lavinia", "Fontana", 1552],
              ["Jackson", "Pollock", 1912],
              ["Henri", "Matisse", 1869],
              ["Frida", "Kahlo", 1907],
              ["Georgia", "O'Keeffe", 1887],
              ["Kara", "Walker", 1969],
              ["Yayoi", "Kusama", 1929],
             ]

theLabels = [a[0][0] + a[1][0] + str(a[2]) for a in theArtists]   # Put the new user labels into this structure
biggest = 0
index = 0
# Add your code here
print(theLabels)
for i in range(len(theLabels)):
    name = theLabels[i]
    last4 = int(name[2:])
    if int(last4) > biggest:
        index = i
        biggest = last4

print(f"{theArtists[index]} is the youngest artist!")
# this code is utter garbage but it works and i dont care otherwise.