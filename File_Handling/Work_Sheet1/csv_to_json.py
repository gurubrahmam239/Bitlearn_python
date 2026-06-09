
"""
Task 10: Data Format Converter (CSV to JSON)
•	Concepts: File I/O, CSV and JSON modules, data transformation, and list comprehensions.
•	Description:
Develop a script that reads data from a CSV file and converts each row into a JSON object. 
The final output should be a JSON file containing an array of these objects.
•	Validation:
Provide a sample CSV file and confirm that the output JSON file accurately represents the CSV content structure
"""
#Convert CSV data to JSON

import csv
import json

data = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        data.append(row)

with open("students.json", "w") as file:
    json.dump(data, file, indent=4)

print("CSV converted to JSON")