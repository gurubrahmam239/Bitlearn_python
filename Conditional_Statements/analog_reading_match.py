
"""
Enter two analog readings. Print "Match" if they are within 5 units of each other, "No Match" otherwise.
Input: 98, 101
Output: Match
"""

#Analog readings
reading1 = 98
reading2 = 101

#Check if readings match
if abs(reading1 - reading2) <= 5:
    print("Match")
else:
    print("No Match")

