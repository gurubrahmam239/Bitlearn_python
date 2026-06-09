
"""
Print the Middle Character of a String
Explanation: Display the character(s) at the center of the string.
Input: "python"
Expected Output: Middle character: 't' and 'h'
"""
#Function to print middle character(s)
def middle_char(text):
    n = len(text)

    if n % 2 == 0:
        print("Middle character:", text[n//2 - 1], "and", text[n//2])
    else:
        print("Middle character:", text[n//2])

#Input string
text = "python"

#Function call
middle_char(text)