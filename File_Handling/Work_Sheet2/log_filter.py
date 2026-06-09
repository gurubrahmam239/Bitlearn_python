
"""
➔	Command-Line Log Filter
Develop a command-line tool using Python’s argparse module that accepts two arguments: a log level (e.g., “ERROR”) 
and a module name. The script should filter the log file to print only those entries matching both criteria.
Challenge: Validate the command-line inputs and provide helpful error messages for invalid or missing arguments.
"""
#Command-Line Log Filter

import argparse

parser = argparse.ArgumentParser()

parser.add_argument("log_level")
parser.add_argument("module")

args = parser.parse_args()

levels = ["INFO", "DEBUG", "WARNING", "ERROR"]

if args.log_level not in levels:
    print("Invalid log level")
else:
    with open("log.txt", "r") as file:
        for line in file:

            parts = line.split()

            if len(parts) < 4:
                continue

            if parts[1] == args.log_level and parts[2] == args.module:
                print(line.strip())