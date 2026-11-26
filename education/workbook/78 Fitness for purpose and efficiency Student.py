# ------------------------------------------------------------
# Global variables
# ------------------------------------------------------------
peppers = ["Cayenne", "Carolina Reaper", "Habanero", "African Bird's Eye", "Banana Pepper"]

scoville = [30000, 1400000, 5000, 175000, 500]


# ------------------------------------------------------------
# Main program
# ------------------------------------------------------------
# If there is a space in the pepper's name, report it
for i in range(len(peppers)):
    pepper = peppers[i]
    if ' ' in str(pepper):
        print(f"contains space: {pepper}")

# Find the largest scoville heat rating and print out the
#   name of the pepper and the rating
maxIndex = 0
index = 0
currMax = 0
for heat in scoville:
    if (heat > currMax):
        currMax = heat
        maxIndex = index
    index = index + 1


if maxIndex != 0:
    print(f"The hottest pepper is {str(peppers[maxIndex])} at {str(currMax)} scovels")