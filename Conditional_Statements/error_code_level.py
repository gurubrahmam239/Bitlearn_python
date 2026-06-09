
"""
Take an error code (integer). Print "Critical" if code ≥1000, "Warning" if 100–999, and "Info" if <100.
Input: 230
Output: Warning
"""

#Input error code
error_code = 230

#Check error level
if error_code >= 1000:
    print("Critical")
elif 100 <= error_code <= 999:
    print("Warning")
else:
    print("Info")