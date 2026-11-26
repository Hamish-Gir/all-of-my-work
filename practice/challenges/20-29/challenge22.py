# Ask the user for their age. Print whether they are old enough to vote. (18 and older)

age = int(input("how old are you? "))
if age >= 18:
    print("you can vote.")
else:
    print("you cannot vote.")