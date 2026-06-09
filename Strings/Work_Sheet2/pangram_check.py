
"""
Check for Pangram
Explanation: Verify if a string contains every letter of the alphabet at least once.
Input: "The quick brown fox jumps over the lazy dog"
Expected Output: Is pangram: Yes
"""
#Function to check if a string is a pangram
def check_pangram(text):
    alphabet = set("abcdefghijklmnopqrstuvwxyz")

    if alphabet <= set(text.lower()):
        print("Is pangram: Yes")
    else:
        print("Is pangram: No")

#Input string
text = "The quick brown fox jumps over the lazy dog"

#Function call
check_pangram(text)