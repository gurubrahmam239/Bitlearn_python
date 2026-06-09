
"""
Mirror Image of a String
Explanation: Reverse the string as if viewing in a mirror.
Input: "abcd"
Expected Output: "dcba"
"""
#Function to create mirror image of a string
def mirror_string(text):
    print(text[::-1])

#Input string
text = "abcd"

#Function call
mirror_string(text)