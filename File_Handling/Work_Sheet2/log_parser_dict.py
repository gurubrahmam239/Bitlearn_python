
"""
Develop a function that reads each line of the log file and parses it into a dictionary with keys: timestamp, 
log_level, module (if available), and message. Return a list of such dictionaries.
Challenge: Handle lines that deviate from the standard format by either skipping them or
 recording an error message
"""
#Parse log file into dictionaries

def parse_logs(file_name):
    logs = []

    with open(file_name, "r") as file:
        for line in file:

            parts = line.strip().split()

            if len(parts) < 4:
                continue

            log = {
                "timestamp": parts[0],
                "log_level": parts[1],
                "module": parts[2],
                "message": " ".join(parts[3:])
            }

            logs.append(log)

    return logs


result = parse_logs("log.txt")

for item in result:
    print(item)