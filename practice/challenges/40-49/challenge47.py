# Ask for a number and check if it is a prime number.

import math

num = float(input("enter a number! "))
is_prime = True
snum = math.sqrt(num)


for i in range(snum, num):
    if num%i == 0:
        is_prime = False
        break

if is_prime == True:
    print("prime")
elif is_prime == False:
    print("not prime!")