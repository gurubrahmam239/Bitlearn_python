
"""
3.	String Manipulation
•	Concepts: String methods, slicing, formatting, and parsing. 
•	Task: 
•	Develop a script that processes log entries by extracting the timestamp, severity, and message from each line. 
•	Validation: Ensure that the parsed elements match the expected values for sample log entries. 
"""
#Parse a log entry and extract details
log_line = "2025-06-06 10:15:30 | ERROR | Database connection failed"
parts = log_line.split(" | ")
timestamp = parts[0]
severity = parts[1]
message = parts[2]
print("Timestamp :", timestamp)
print("Severity  :", severity)
print("Message   :", message)