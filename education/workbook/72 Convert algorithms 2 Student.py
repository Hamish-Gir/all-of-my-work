# ------------------------------------------------------------
# Global variables
# ------------------------------------------------------------
# =====> Write your code here
number = 0
# ------------------------------------------------------------
# Main program
# ------------------------------------------------------------
# =====> Write your code here
# Get the user input
number = int(input("input: "))
if number == 1:
    print("Low voltage - window is opaque")
elif number == 2:
    print("Medium voltage - window is partially transparent")
elif number == 3:
    print("High voltage - window is fully transparent")
else:
    print("invalid input")