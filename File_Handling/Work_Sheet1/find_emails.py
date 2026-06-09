
"""
4.	Regular Expressions (Optional)
•	Concepts: Pattern matching using Python’s re module for search, match, and substitution tasks. 
•	Task: 
•	Write a function to extract email addresses or specific patterns from a block of text using regular expressions. 
•	Validation: Provide several test cases to confirm that the function correctly identifies or rejects entries. 
"""
import re
text = "My email is guru@gmail.com and support@test.com"
emails = re.findall(r'\S+@\S+', text)
print(emails)