# Ask the user for a temperature in Fahrenheit and print the temperature in Celsius.

fahrenheit = float(input("What is the temperature in Fahrenheit? "))
celsius = (fahrenheit - 32) * 5/9
print(f"Temperature in Celsius: {celsius}")