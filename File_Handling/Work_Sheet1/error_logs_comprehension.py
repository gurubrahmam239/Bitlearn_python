
"""
8.	List and Dictionary Comprehensions
•	Concepts: Using comprehensions for concise and efficient data transformations. 
•	Task: 
•	Write a script that filters out and transforms a list of log entries using list comprehensions (for instance, extracting only error messages). 
•	Validation: Confirm that the resultant list contains only the expected entries. 
"""
# Extract only ERROR log entries using list comprehension
logs = [
    "INFO System started",
    "ERROR Database failed",
    "WARNING Low memory",
    "ERROR Connection lost"
]

error_logs = [log for log in logs if "ERROR" in log]
print(error_logs)