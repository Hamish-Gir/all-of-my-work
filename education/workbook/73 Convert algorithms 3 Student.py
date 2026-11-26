# ------------------------------------------------------------
# Import libraries
# ------------------------------------------------------------
# =====> Write your code here
import random
# ------------------------------------------------------------
# Global variables
# ------------------------------------------------------------
# =====> Write your code here
user = ""
number = 0
# ------------------------------------------------------------
# Main program
# ------------------------------------------------------------
# =====> Write your code here
while user != "Q":
    number = random.randint(1,100)
    if number % 2 == 0:
        print(f"{number} is even")
    else:
        print(f"{number} is odd")
    user = input("press Q and enter to quit, anything else to continue: ")