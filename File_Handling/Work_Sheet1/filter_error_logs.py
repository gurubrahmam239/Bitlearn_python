
"""
2.	File I/O Operations
•	Concepts: Reading from and writing to files, handling file paths, and using context managers. 
•	Task: 
•	Create a script that reads a log file, filters specific lines (e.g., containing "ERROR"), and writes the filtered content to a new file. 
•	Validation: Check that the output file contains only the lines that meet the filter criteria. 
"""
#Read a log file and store only ERROR lines
with open("log.txt", "r") as source_file, open("error_log.txt", "w") as target_file:

    for line in source_file:
        if "ERROR" in line:
            target_file.write(line)
print("Filtered lines saved successfully.")