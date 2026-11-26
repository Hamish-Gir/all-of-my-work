# Ask the user for a number of days and print the number of hours, minutes, and seconds.

days = int(input("Enter the number of days: "))
hours = days * 24
minutes = hours * 60
seconds = minutes * 60
print(f"{days} days is {hours} hours, {minutes} minutes, and {seconds} seconds.")