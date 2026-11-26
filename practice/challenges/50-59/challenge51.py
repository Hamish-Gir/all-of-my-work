# Do the above (challenge 50), but with a limit of 5 tries before locking the account

gpass = input("enter a password! ")
cpass = "password123"
tries = 5
while gpass != cpass and tries > 1:
    gpass = input("enter a password! ")
    tries -= 1
if tries == 1:
    print("account locked!")
else:
    print("access granted!")