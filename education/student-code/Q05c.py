#Q05c.py   
present_count = 0
absent_count = 0
answer = ""
# write the looping structure here
while answer != "x":
    answer = input("Enter P for present, A for absent and X to print totals: ").lower
    if answer == "p":
        present_count += 1
    elif answer == "a":
        absent_count += 1
    elif answer == "x":
        break
    else:
        print("invalid")

# end loop and print output
student_total = present_count + absent_count
print(f"Of the {student_total} students in the class: {present_count} were present and {absent_count} were absent.")
