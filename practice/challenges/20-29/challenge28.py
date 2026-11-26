# Ask for a number and check if it is divisible by both 3 and 5.

num = int(input("enter number: "))

if num % 3 == 0 and num % 5 == 0:
    print(f"{num} is divisible by both 3 and 5")
else:
    print(f"{num} is not divisible by both 3 and 5")