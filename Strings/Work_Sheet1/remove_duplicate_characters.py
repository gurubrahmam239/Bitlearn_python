
"""
Eliminate Duplicate Characters from a String
Explanation: Log Session a new string containing only the first occurrence of each character.
Input: "programming"
Expected Output: "progamin"
"""
#Function to remove duplicate characters
def remove_duplicates(text):
    result = ""

    for ch in text:
        if ch not in result:
            result += ch

    print(result)

#Input string
text = "programming"

#Function call
remove_duplicates(text)