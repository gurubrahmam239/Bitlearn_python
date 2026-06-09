
"""
Find the Maximum Frequency Character
Explanation: Determine which character appears most frequently in the string.
Input: "banana"
Expected Output: Maximum frequency character: 'a'
"""

#Function to find the maximum frequency character
def max_frequency_char(text):
    max_count = 0
    max_char = ""

    for ch in text:
        if text.count(ch) > max_count:
            max_count = text.count(ch)
            max_char = ch

    print("Maximum frequency character:", max_char)

#Input string
text = "banana"

#Function call
max_frequency_char(text)