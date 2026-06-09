
"""
Task 12: Custom Log Filter with Criteria
•	Concepts: Advanced string manipulation, regular expressions, file I/O, and dictionary usage.
•	Description:
Write a script that reads a log file and filters entries based on custom criteria—such as logs within a specific time range or containing a particular keyword pattern. Employ regex to accurately extract and process these elements.
•	Validation:
Run the script on sample log data and confirm that the filtered output matches the specified criteria.
"""
#Filter log entries containing ERROR
import re

with open("log.txt", "r") as file:
    for line in file:
        if re.search("ERROR", line):
            print(line.strip())