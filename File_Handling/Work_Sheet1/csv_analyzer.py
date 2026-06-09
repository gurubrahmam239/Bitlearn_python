
"""
Task 7: CSV Data Analyzer
•	Concepts: File I/O, data structures (lists and dictionaries), list comprehensions, and basic data analysis.
•	Description:
Develop a script that reads a CSV file containing columns such as "TestCase," "Status," and "ExecutionTime." The script should produce a summary report showing counts for each status (e.g., Passed, Failed) and compute the average execution time.
•	Validation:
Use a sample CSV file and compare the output summary with expected statistics.
"""
#CSV Data Analyzer

import csv

status_count = {}
total_time = 0
rows = 0

with open("testcases.csv", "r") as file:
    data = csv.DictReader(file)

    for row in data:
        status = row["Status"]
        time = float(row["ExecutionTime"])

        status_count[status] = status_count.get(status, 0) + 1
        total_time += time
        rows += 1

average_time = total_time / rows

print("Status Summary:", status_count)
print("Average Execution Time:", average_time)