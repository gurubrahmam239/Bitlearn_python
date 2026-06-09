
"""
Task 3: Log Parser
Covers: String manipulation and regular expressions
Description: Extract and format key details (timestamp, severity, message) from each log entry.
"""
#Extract timestamp, severity and message

log = "2025-06-06 10:15:30 | ERROR | Database failed"
parts = log.split(" | ")
print("Timestamp:", parts[0])
print("Severity :", parts[1])
print("Message  :", parts[2])