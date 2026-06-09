
"""
Given the status of three LEDs (on/off as 1/0), print which LEDs are ON. If all are off, print "All LEDs off".
Input: 0, 1, 0
Output: LED2 ON
"""

#LED statuses
led1 = 0
led2 = 1
led3 = 0

#Check which LEDs are ON
if led1:
    print("LED1 ON")

if led2:
    print("LED2 ON")

if led3:
    print("LED3 ON")

if not (led1 or led2 or led3):
    print("All LEDs off")