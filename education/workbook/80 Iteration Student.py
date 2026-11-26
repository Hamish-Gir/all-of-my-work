#--------------------------------------------------------------------
# Constants
#--------------------------------------------------------------------
ON_ROLL = 3722          # Students enrolled in college

#--------------------------------------------------------------------
# Global variables
#--------------------------------------------------------------------
# INDEX               0        1         2           3           4
languageTable = ["French", "Italian", "Spanish", "Mandarin", "German"]
enrollmentNumbers = [366, 130, 494, 79, 243]
# =====> Write your code here
#--------------------------------------------------------------------
# Main program
#--------------------------------------------------------------------
# =====> Write your code here
total = sum(enrollmentNumbers)
totalPerc = round(((total / ON_ROLL) * 100), 2)

for i in range(len(languageTable)):
    print(f"{languageTable[i]} {enrollmentNumbers[i]} {round((enrollmentNumbers[i] / ON_ROLL) * 100, 2)}")
print(f"total for languages is: {total} {totalPerc}")