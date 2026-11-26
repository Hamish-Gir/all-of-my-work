age1 = int(input("Enter age of first person: "))
age2 = int(input("Enter age of second person: "))

if age1 > age2:
    print(f"{age1} is older than {age2}.")
elif age1 < age2:
    print(f"{age2} is older than {age1}.")
else:
    print(f"{age1} and {age2} are of the same age.")