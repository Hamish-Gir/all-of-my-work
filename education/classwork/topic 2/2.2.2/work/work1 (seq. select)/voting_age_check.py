# check age for voting
age = int(input("how old are you? "))
if age >= 18:
    print("you can vote!")
elif age < 18:
    print("you cannot vote!")
else:
    print("error, you do not exist (or you made a typo, or your a time traveler)")