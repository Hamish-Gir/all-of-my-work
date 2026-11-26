# ------------------------------------------------------------
# Global variables
# ------------------------------------------------------------
varieties = ["lobster", "cuttlefish", "crab", "whelks",
           "scallops", "sea bass", "red mullet"]

likes = []
total = 0
outString = ""
layout = "you like a total of {} varieties"
# =====> Write your code here

# ------------------------------------------------------------
# Main program
# ------------------------------------------------------------
# =====> Write your code here
for variety in varieties:
    response = input(f"Do you like {variety}? ").strip().upper()
    if response == "Y":
        likes.append(variety)
        total += 1

outString = layout.format(total)
for like in likes:
    outString += f" {like}"

print(outString)