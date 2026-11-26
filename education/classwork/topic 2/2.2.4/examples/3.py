"""
password:
- >1 uppercase and lowercase char
- special char
- numnbers
- >= 8 chars
"""


speclist = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "+", "<", ">", "?", "|"]

password = input("whats your password: ")
if len(password) < 8:
    print("password has <8 chars in it!")
else:
    speccount = 0
    upcount = 0
    lowercount = 0
    numcount = 0
    for letter in password:
        if letter.isdigit():
            numcount += 1
        if letter in speclist:
            speccount += 1
        if letter.isalpha():
            if letter.isupper():
                upcount += 1
            else:
                lowercount += 1

    print(f"{speccount}, {upcount}, {lowercount}, {numcount}")
    if speccount > 0 and upcount > 0 and lowercount > 0 and numcount > 0:
        print(f"{password} is valid")