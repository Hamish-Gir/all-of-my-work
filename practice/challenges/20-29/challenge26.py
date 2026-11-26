# Ask the user for a score (out of 100). Print the grade (A, B, C, D, F). (you decide perc)

score = int(input("Enter your score (out of 100): "))
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")