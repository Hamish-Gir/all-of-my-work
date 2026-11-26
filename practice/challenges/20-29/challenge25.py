# Ask the user for a password. Print "Correct" or "Incorrect". (set the password to something)

password = input("whats the password? ")

while password != "secret":
    print("Incorrect")
    password = input("whats the password? ")
print("Correct")