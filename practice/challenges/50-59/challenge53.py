# Use a nested loop to print a 5x5 grid of asterisks.
length = int(input("enter length of grid: "))
height = int(input("enter height of grid: "))

for i in range(height):
    print("*" * length)