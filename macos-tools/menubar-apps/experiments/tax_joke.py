Tax = 0
income = int(input("income"))


if income < 1000000000:
    Tax = 100
   
    if Tax == 100:
        print(f"You now owe ${income} to the US of A Government \n -Donald J Trump")

if income > 1000000000:
    Tax = 0
   
    if Tax == 0:
        print(f"We now owe you ${income} ")
        
        

