# Ask the user to enter numbers until they enter 'done', then print the average.
count = 0
i = 0
n = 0
while n != "done":
    n = input("enter a number! ('done' to finish!) ")
    if n.isdigit():
        count += int(n)
        i += 1
print(f"the average is: {count/i}!")