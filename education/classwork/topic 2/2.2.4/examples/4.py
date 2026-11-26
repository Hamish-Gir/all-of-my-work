email = input("enter mail: ")
parts = email.split("@")
if len(parts) == 2:
    username = parts[0]
    domain = parts[1]
    if len(username) < 7:
        print("invalid user")
    else:
        # last 4 digits of name
        last4 = username[-4]
        if not last4.isdigit():
            print("last 4 chaarsrs must be digits")
        if domain != "marlboroughcollege.my":
            print("incorrect domain")
else:
    print("invalid email.")

print("valid")