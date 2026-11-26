# Create a number guessing game. (you set the boundaries)
import random
number = random.randint(1, 50)
gnum = 0
while gnum != number:
    gnum = int(input("computer is thinking of number please guess it: "))
print("you got it!")