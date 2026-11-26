# Use a while loop to repeatedly ask for a password until the correct one is entered.

gpass = input("enter a password! ")
cpass = "password123"
while gpass != cpass:
    gpass = input("enter a password! ")
print("access granted!")
# The code prompts the user to enter a password and continues to ask for it until the correct password is entered.
# Once the correct password is entered, it prints "access granted!".
# This is a simple password validation program.
# The user is prompted to enter a password, and the program checks if it matches the predefined password.
# If it does not match, the user is prompted to enter the password again.
# This loop continues until the user enters the correct password, at which point the program prints a
# success message.
# The program uses a while loop to keep asking for the password until the correct one is entered
# and uses a simple string comparison to check if the entered password matches the predefined one.
# The program is straightforward and serves as a basic example of input validation using loops.
# The program can be extended to include more features, such as limiting the number of attempts,
# providing hints, or logging attempts for security purposes.
# This code is a simple password validation program that uses a while loop to repeatedly ask the user