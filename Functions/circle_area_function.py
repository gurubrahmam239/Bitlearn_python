
"""
Question: Write a function area_of_circle(radius) that returns the area (πr²) of a circle for the given radius.
Sample data:
print(area_of_circle(3))
Expected output:
28.274333882308138
"""

import math

#Function to calculate the area of a circle
def area_of_circle(r):
    return math.pi*(r**2)

#Display the result
print(area_of_circle(3))