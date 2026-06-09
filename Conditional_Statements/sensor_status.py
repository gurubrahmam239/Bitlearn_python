
"""
If a sensor value is outside the range 100–900, print "Sensor Fault". If within, print "Sensor OK".
Input: 950
Output: Sensor Fault
"""
#Input sensor value
sensor_value = 950

#Check sensor status
if sensor_value < 100 or sensor_value > 900:
    print("Sensor Fault")
else:
    print("Sensor OK")