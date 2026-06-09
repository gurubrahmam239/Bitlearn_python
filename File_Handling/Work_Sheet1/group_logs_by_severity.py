
"""
7.	Data Structures: Lists, Dictionaries, and Sets
•	Concepts: Efficient use of lists, dictionaries, tuples, and sets to store and manipulate data. 
•	Task: 
•	Given a list of log lines, group them by severity (e.g., INFO, WARNING, ERROR) using a dictionary. 
•	Validation: Verify that the dictionary keys and counts correctly reflect the distribution of log entries. 
"""
# Group log entries by severity
logs = [
    "INFO System started",
    "ERROR Database failed",
    "WARNING Low memory",
    "INFO User logged in",
    "ERROR Connection lost"
]

severity_count = {}
for log in logs:
    level = log.split()[0]

    if level in severity_count:
        severity_count[level] += 1
    else:
        severity_count[level] = 1
print(severity_count)