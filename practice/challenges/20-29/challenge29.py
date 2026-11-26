# Create a simple login system asking for a username and password. (just pass fail, no need for loop)

usern = input("whats your username? ")
userp = input("whats your password? ")
if usern == "cooldude63" and userp == "password123$":
    print("correct, you shall pass!")
else:
    print("wrong user or password, you shall not pass.")