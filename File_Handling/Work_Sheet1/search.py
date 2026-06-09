
"""
9.	Command-line Argument Parsing (Optional)
•	Concepts: Utilizing modules like argparse for handling command-line arguments. 
•	Task: 
•	Develop a script that accepts a file name and a search term as command-line arguments, processes the file, and prints matching lines. 
•	Validation: Run the script with various arguments to ensure that the output changes as expected. 

"""
import argparse
parser = argparse.ArgumentParser()
parser.add_argument("filename")
parser.add_argument("word")
args = parser.parse_args()
with open(args.filename, "r") as file:
    for line in file:
        if args.word in line:
            print(line.strip())