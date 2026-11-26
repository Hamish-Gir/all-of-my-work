# Ask for the time of day (morning 10% off, afternoon 5% off, evening full price) and a user's age (pre teen and pensioners: 50% off, teens 25%, adult full price) to determine a movie ticket price. (you set the base cost and then calculate from there)

price = 10
time = input("what time of day is it? (morning, afternoon, evening) ")

if time == "morning":
    print(f"the price is {price * 0.9}!")
elif time == "afternoon":
    print(f"the price is {price * 0.95}!")
elif time == "evening":
    print(f"the price is {price * 1}!")