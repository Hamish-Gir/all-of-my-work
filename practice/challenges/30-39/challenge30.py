# Ask for a number representing a month (1-12) and print the number of days in that month (non leap year).

month = int(input("what month? (1-12) "))
mnthlst = ["january", "feburary", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
print(f"{mnthlst[month-1]} has {days[month-1]} days!")