import math

def circumference(radius):
    return 2 * math.pi * radius

r = float(input("enter the radius: "))
print("the circumference:", circumference(r))