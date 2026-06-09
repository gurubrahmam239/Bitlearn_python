
"""
6.	Functions and Modular Programming
•	Concepts: Function definitions, parameters, return values, and basic modular design. 
•	Task: 
•	Refactor one of the earlier tasks (such as log parsing) into reusable functions and modules. 
•	Validation: Test the functions independently to ensure they work correctly with predefined inputs. 
"""
#Function to parse a log entry

def parse_log(log_line):
    parts = log_line.split(" | ")
    timestamp = parts[0]
    severity = parts[1]
    message = parts[2]
    return timestamp, severity, message

log = "2025-06-06 10:15:30 | ERROR | Database error"
time, level, msg = parse_log(log)
print(time)
print(level)
print(msg)