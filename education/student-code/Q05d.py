#Q05d.py
grades = [
    78, 85, 92, 67, 74,
    88, 91, 58, 69, 73,
    80, 84, 77, 95, 62,
    71, 89, 90, 68, 76,
    83, 98, 59, 94, 72,
    81, 86, 93, 65, 79
]
max_grade = 0
min_grade = 9999

# write the looping structure here to processes each grade

length = len(grades)

for i in range(length):     # 1 mark
    if grades[i] > max_grade:
        max_grade = grades[i]
    elif grades[i] < min_grade:
        min_grade = grades[i]     # 1 mark

# end loop and print final outputs
print(f"Max grade was: {max_grade}")
print(f"Min grade was: {min_grade}")
