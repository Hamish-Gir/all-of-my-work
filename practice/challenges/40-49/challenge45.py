# Ask the user for a series of numbers (ending with -1) and print their sum. I.e. -1 to exit and calculate SUM
num = 0
total = 0
while num != -1:
    num = int(input("enter number, -1 to exit: "))
    total = num + total
print(total)