# Write a program that produces a random number between 1 and 10 and counts how many guesses it takes the user to get the correct answer
import random
rnum = random.randint(1,10)
gnum = 0
n = 0
while gnum != rnum:
    gnum = int(input("guess a number 1-10! "))
    if gnum != rnum:
        print("try again!")
    n = n + 1
print(f"you got it in {n} guesses!")