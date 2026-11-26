# Ask the user for a number. Print whether the number is positive, negative, or zero. (20 is missing mrmcd why are you ommiting #20)

num = int(input("whats the number?: "))
if num > 0:
    print(f"{num} is positive")
elif num < 0:
    print(f"{num} is negative")
else:
    print(f"{num} is zero")