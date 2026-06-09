
"""
Task 4: Modular Code Development
Covers: Functions, modular programming, and data structures
Description: Refactor the log parser into reusable functions, and group log entries by severity using dictionaries.
"""
#Reusable function to get severity

def get_severity(log):
    return log.split(" | ")[1]

logs = [
    "2025-06-06 | INFO | Started",
    "2025-06-06 | ERROR | Database failed",
    "2025-06-06 | WARNING | Low memory",
    "2025-06-06 | ERROR | Connection lost"
]

severity_count = {}

for log in logs:
    level = get_severity(log)

    if level in severity_count:
        severity_count[level] += 1
    else:
        severity_count[level] = 1

print(severity_count)