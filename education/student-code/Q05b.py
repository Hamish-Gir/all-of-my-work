#Q05b.py   
name = input("Please enter your name: ")
num1 = int(input("Enter Number: "))
num2 = int(input("Enter Number: "))
num3 = int(input("Enter Number: "))
max_mark = -99

# write the if statement to output the largest of the 3 numbers
if num1 > num2:
    max_mark = num1
elif num2 > num3:
    max_mark = num2
else:
    max_mark = num3


#output
print(f"{name} highest mark was {max_mark}/100")