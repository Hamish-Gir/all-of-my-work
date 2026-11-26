# cylinder calculator
import math
PI = math.pi
radius = int(input("enter radius: "))
height = int(input("enter height: "))
print(f"the surface area is {(2 * PI * radius * height) + (2 * PI * radius**2)}")