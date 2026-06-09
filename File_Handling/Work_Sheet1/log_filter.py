
"""
Task 2: Log Filter
Covers: File I/O and exception handling
Description: Process a log file to extract lines containing "ERROR" and write them to a new file, handling missing files gracefully.
"""
#Extract ERROR lines from a log file

try:
    with open("log.txt", "r") as file, open("errors.txt", "w") as out:
        for line in file:
            if "ERROR" in line:
                out.write(line)

    print("ERROR lines saved.")

except FileNotFoundError:
    print("File not found")