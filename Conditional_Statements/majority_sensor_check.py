
"""
Given three sensor readings, print "Majority High" if at least two readings are above 
a threshold (e.g., 50), otherwise "Majority Low".
Input: 40, 65, 70
Output: Majority High
"""

#Sensor readings
s1 = 40
s2 = 65
s3 = 70

#Threshold value
threshold = 50

#Count readings above threshold
count = 0

if s1 > threshold:
    count += 1
if s2 > threshold:
    count += 1
if s3 > threshold:
    count += 1

#Determine majority
if count >= 2:
    print("Majority High")
else:
    print("Majority Low")