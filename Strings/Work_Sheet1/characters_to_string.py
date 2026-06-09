
"""
Convert a List or Tuple of Characters to a String
Explanation: Combine list/tuple elements into a single string.
Input: ['p', 'y', 't', 'h', 'o', 'n']
Expected Output: "python"
"""
#Function to convert list of characters to a string
def characters_to_string(chars):
    print("".join(chars))

#Input list
chars = ['p', 'y', 't', 'h', 'o', 'n']

#Function call
characters_to_string(chars)