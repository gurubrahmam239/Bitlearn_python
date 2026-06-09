
"""
Given a digital input value (0–255), determine and print which of 4 quadrants it falls into:
- 0–63, 64–127, 128–191, 192–255
"""


#Input digital value
value = 150

#Determine the quadrant
if 0 <= value <= 63:
    print("Quadrant 1")
elif 64 <= value <= 127:
    print("Quadrant 2")
elif 128 <= value <= 191:
    print("Quadrant 3")
elif 192 <= value <= 255:
    print("Quadrant 4")
else:
    print("Invalid Input")