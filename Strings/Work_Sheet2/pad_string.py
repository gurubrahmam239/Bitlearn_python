
"""
Pad a String with Characters
Explanation: Add extra characters (like *, space, or 0) to the left or right of a
 string to reach a desired length.
Input: "cat", Length = 6, Pad char = "*"
Expected Output: "***cat"
"""
#Function to pad a string on the left
def pad_string(text, length, pad_char):
    result = text.rjust(length, pad_char)
    print(result)

#Input
text = "cat"
length = 6
pad_char = "*"

#Function call
pad_string(text, length, pad_char)