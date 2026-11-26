# valid percentage
valid_data = False
while valid_data == False:
    number = input("enter a percentage: ")
    if number.isdigit():
        if len(number) < 4300:
            number = int(number)
            if number >= 0 and number <= 100:
                print(f"you scored {number} percent!")
                valid_data = True
            else:
                print("YOUR NUMBER DOESNT FIT IN 0-100 IDIOT")
        else:
            print("THIS IS WAYYYY TO BIG IDIOT")
    else:
        print("YOU ENTERED NOT A NUMBER DUMMY")


print("exiting program. please come again.")