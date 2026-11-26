# Ask for a year and determine if it is a leap year.

year = int(input("what year? "))
if year % 4 == 0:
    print("this is a leap year")
else:
    print("this is not a leap year")