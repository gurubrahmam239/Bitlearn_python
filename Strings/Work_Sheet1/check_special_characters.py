
"""
Check if a String Contains Special Characters
Explanation: Check if the string contains characters other than letters or numbers.
Input: "Hello@123"
Expected Output: Contains special character: Yes
"""

#Function to check for special characters
def check_special_char(text):
    for ch in text:
        if not ch.isalnum():
            print("Contains special character: Yes")
            return

    print("Contains special character: No")

#Input string
text = "Hello@123"

#Function call
check_special_char(text)