# valid email
valid_data = False
while valid_data == False:
    email = input("please enter a student MCM address: ")
    at_index = email.find("@")
    if at_index > 0:
        print("has at least 1 @ symbol")
        domain = email[at_index + 1:]
        username = email[:at_index]
        if domain == "marlboroughcollege.my":
            print("this is a MCM email, now check username is valid")
            length_username = len(username)
            last4 = length_username - 4
            last4_chars = username[last4:]
            first_chars = username[:last4]
            if last4_chars.isdigit():
                print("ends in 4 numbers, seems valid to me ngl")
                if len(first_chars) >= 3:
                    print("this is a correctly lengthed name")
                    if int(last4_chars) < 9999 and int(last4_chars) > 2012:
                        print("this is a student!")
                        valid_data = True
                    else:
                        print("this is NOT a correct graduation brotatochip 🥀")
                else:
                    print("this is a incorrectly lengthed name!")
            else:
                print("doesnt end in 4 numbers dis aint no student here")
        else:
            print(f"this email, {domain}, doesnt match MCM's, please try again")
    else:
        print("your email is missing an @ symbol, please try again")