# Ask the user for a number n and print the first n numbers of the Fibonacci sequence.
n = int(input("enter a number?: "))
a = 0
b = 1
for i in range(n):
    print(a)
    a, b = b, a + b