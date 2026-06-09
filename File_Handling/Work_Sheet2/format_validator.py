
"""
➔	Format Validator with Exception Handling
Create a script that reads the log file and identifies lines that do not match the expected log format. For each misformatted line, log a warning with its line number while continuing to process the rest of the file.
Challenge: Ensure that your solution uses try-except blocks to catch and handle exceptions without crashing.
"""
#Format Validator with Exception Handling

try:
    with open("log.txt", "r") as file:

        line_no = 0

        for line in file:
            line_no += 1

            try:
                parts = line.split()

                if len(parts) < 4:
                    raise ValueError("Invalid format")

            except ValueError:
                print("Warning: Invalid log at line", line_no)

except FileNotFoundError:
    print("Log file not found")