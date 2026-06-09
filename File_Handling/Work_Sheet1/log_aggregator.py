
"""
Task 9: Directory Log Aggregator
•	Concepts: File I/O, directory traversal (using modules such as os or glob), string manipulation, and aggregation using dictionaries.
•	Description:
Write a script that scans a specified directory for all .log files, processes each file, and aggregates counts of different log levels (e.g., INFO, WARNING, ERROR) into a single summary dictionary.
•	Validation:
Place several sample log files in a test directory and verify that the aggregated counts correctly reflect the combined data from all files.
"""
#Directory Log Aggregator

import os

counts = {}

for file_name in os.listdir("logs"):
    if file_name.endswith(".log"):

        with open("logs/" + file_name, "r") as file:
            for line in file:
                level = line.split()[0]

                counts[level] = counts.get(level, 0) + 1

print(counts)