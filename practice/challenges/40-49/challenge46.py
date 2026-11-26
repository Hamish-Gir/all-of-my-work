# Print the next 10 leap years.
currentyear = int(input("whats the current year?: "))

if currentyear % 4 == 0:
    for i in range(10):
        print(currentyear + i*4)
elif currentyear % 4 != 0:
    for i in range(1, 11):
        if (currentyear + i) % 4 == 0:
            for j in range(10):
                print(currentyear + i + j*4)
            break