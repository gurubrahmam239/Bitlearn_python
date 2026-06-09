
"""
Remove Punctuation from a String
Explanation: Remove all punctuation marks, keeping only letters, digits, and spaces.
Input: "Hello, world! How are you?"
Expected Output: "Hello world How are you"
"""
import string

#Function to remove punctuation
def remove_punctuation(text):
    result = ""

    for ch in text:
        if ch not in string.punctuation:
            result += ch

    print(result)

#Input string
text = "Hello, world! How are you?"

#Function call
remove_punctuation(text)