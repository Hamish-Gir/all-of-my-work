# Ask the user for their gross pay and a tax rate. Print their net pay.

gross_pay = float(input("What is your gross pay? "))
tax_rate = float(input("What is the tax rate (decimal- so 12% would be 0.12)? "))
net_pay = gross_pay * (1 - tax_rate)
print(f"Net pay: {net_pay}")