# Ask the user for two numbers. Print the highest of the two numbers. (or if the number is equal)

num1 = int(input("whats the first number?: "))
num2 = int(input("whats the second number?: "))
if num1 > num2:
    print(f"{num1} is the highest number")
elif num2 > num1:
    print(f"{num2} is the highest number")
else:
    print("the numbers are equal")