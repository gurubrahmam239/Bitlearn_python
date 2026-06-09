
"""
Rotate a String by k Positions
Explanation: Shift characters in the string to the right by k positions.
Input: String = "hello", k = 2
Expected Output: "lohel"
"""
#Function to rotate a string by k positions
def rotate_string(text, k):
    k = k % len(text)
    print(text[-k:] + text[:-k])

#Input
text = "hello"
k = 2

#Function call
rotate_string(text, k)