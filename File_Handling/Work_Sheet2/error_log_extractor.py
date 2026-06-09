
"""
➔	Error Log Extractor
Using basic string manipulation (without regex), write a script that filters and prints all log entries containing the word “ERROR”.
Challenge: Verify that only well-formed error lines are extracted while ignoring misformatted lines
"""
#Error Log Extractor

with open("log.txt", "r") as file:
    for line in file:

        parts = line.split()

        if len(parts) < 3:
            continue

        if parts[1] == "ERROR":
            print(line.strip())