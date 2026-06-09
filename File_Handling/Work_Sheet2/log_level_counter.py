
"""
➔	Log Level Counter
Write a script that reads the provided log file and counts the number of occurrences of each log level (INFO, DEBUG, WARNING, ERROR) using file I/O and dictionaries. Avoid using regular expressions for this task.
Challenge: Ensure your code gracefully handles lines that do not follow the expected format.
"""

#Log Level Counter
counts = {
    "INFO": 0,
    "DEBUG": 0,
    "WARNING": 0,
    "ERROR": 0
}

with open("log.txt", "r") as file:
    for line in file:

        parts = line.split()

        if len(parts) < 2:
            continue

        level = parts[1]

        if level in counts:
            counts[level] += 1

print(counts)