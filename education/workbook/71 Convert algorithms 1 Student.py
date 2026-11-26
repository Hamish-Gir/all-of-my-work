# ------------------------------------------------------------
# Global variables
# ------------------------------------------------------------
# =====> Write your code here
today, month, day = "", "", ""
height = 0.0
age = 0
# ------------------------------------------------------------
# Main program
# ------------------------------------------------------------
# =====> Write your code here
today = input("what day is it? ")
month = input("what month is it? ")
day = input("what day is it? ")
height = float(input("what is your height in cm? "))
age = int(input("what is your age? "))
print(f"today is {today}, {day} of {month}")
print(f"height devided by age: {height/age}")