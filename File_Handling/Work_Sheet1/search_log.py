
"""
Task 5: Command-Line Tool
Covers: Command-line argument parsing and list comprehensions
Description: Create a script that accepts file names and search terms from the command line, processes logs, and outputs filtered results.
"""
#Command-line log search tool

import sys

file_name = sys.argv[1]
search_word = sys.argv[2]

with open(file_name, "r") as file:
    lines = file.readlines()

result = [line.strip() for line in lines if search_word in line]

for item in result:
    print(item)