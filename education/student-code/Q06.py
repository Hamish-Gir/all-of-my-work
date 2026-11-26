#Q06.py
# 2D array: 7 days, 3 readings per day
temperatures = [    # index
    [20, 32, 20],   # 0
    [22, 29, 17],   # 1  
    [21, 30, 19],   # 2
    [24, 33, 22],   # 3
    [26, 35, 25],   # 4  
    [23, 32, 23],   # 5
    [23, 32, 21]    # 6
]

# hottest_day
#          0          1           2           3          4          5          6
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

index = 0 # tracks the index of each row of temperature
total_all = 0 # total of all the temperature
count_all = 0 # count the number of all temps taken this week
max_day_temps = -999 # total temps of the day with highest value
hottest_day = -1 # index of the hottest day

# loop to process each day of the week
# ---- start of missing code --------#

ave_high_day = 0 # i tried a solution without this variable, evidently did not work :(
for i in range(len(temperatures)):     # 1 mark     # 1 mark (used i in place of index, that is good.)
    # += len option works really well, accounts for it we increase the number of readings per day.
    count_all += len(temperatures[i]) # i tried something else outside the loop which diddnt work :( <-- as above, this is good.     # 1 mark
    total_all += sum(temperatures[i])     # 1 mark
    if sum(temperatures[i])/3 > ave_high_day: # comparing the current average to the hottest average      # 1 mark
        hottest_day = i # making the hottest day the hottest day     # 1 mark
        ave_high_day = sum(temperatures[i])/3 # the AVERAGE temprature of the hottest day     # 1 mark
        max_day_temps = sum(temperatures[i]) # the SUM of the tempratures of the hottest day     # 1 mark

# ---- end of missing code --------#    
# end loop

# calculations and final outputs
ave_all = total_all / count_all
print(f"Hottest average day: {days[hottest_day]}")
print(f"Average temperature for that day: {max_day_temps/3:.2f}")
print(f"Average temperature for the whole week: {ave_all:.2f}")