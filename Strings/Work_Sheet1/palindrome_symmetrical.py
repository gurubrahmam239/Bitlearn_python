
"""
Check if a String is a Palindrome or Symmetrical
Explanation: A palindrome reads the same forwards and backwards (e.g., "madam"). A symmetrical string has matching halves.
Input: "madam"
Expected Output:
Palindrome: Yes
Symmetrical: Ye
"""

#Function to check palindrome
def check_string(s):
    if s == s[::-1]:
        print("Palindrome: Yes")
    else:
        print("Palindrome: No")

    mid = len(s) // 2

    if s[:mid] == s[-mid:]:
        print("Symmetrical: Yes")
    else:
        print("Symmetrical: No")

#Input string
s = "madam"

#Function call
check_string(s)