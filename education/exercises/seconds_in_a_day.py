# Seconds in a day program

# -------------------------
# Subprograms
# -------------------------
def seconds_to_hours(seconds):
    return seconds / 60 / 60



def seconds_to_minutes(seconds):
    return seconds / 60



def seconds_remaining(seconds):
    return seconds % 60



# -------------------------
# Main program
# -------------------------
scnds = int(input("Enter the number of seconds: "))
hours = round(seconds_to_hours(scnds), 2)
minutes = round(seconds_to_minutes(scnds), 2)
seconds = round(seconds_remaining(scnds), 2)
print(hours, "hours", minutes, "minutes", seconds, "seconds")
