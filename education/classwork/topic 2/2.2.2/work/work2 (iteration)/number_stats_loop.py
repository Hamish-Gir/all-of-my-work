# Write a program that asks for numbers repeatedly and stops when the user enters 0. Display the sum and average of those numbers.
# set initial variables.
min = 999999999999999999999999999999999
max = -99999999
count = 0
sum = 0
n = 0
ave = 0

# looping structure while n not negative
while n >= 0:
    n = int(input("enter a number! (enter anything below 1 to stop!): "))
    if n < 0:
        break
    sum = sum + n
    count = count + 1
    if n > max:
        max = n
    if n < min:
        min = n
    
ave = sum / count
print(f"average is {ave}!")
print(f"sum is {sum}!")
print(f"biggest is {max}!")
print(f"smallest is {min}!")