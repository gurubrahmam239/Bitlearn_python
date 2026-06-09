
"""
Identify the Least Frequent Character in a String
Explanation: Find the character(s) that occur(s) the fewest times in a string.
Input: "statistics"
Expected Output: Least frequent character: 'a'
"""
#Function to find the least frequent character
def least_frequent_char(text):
    min_count = text.count(text[0])
    least_char = text[0]

    for ch in text:
        if text.count(ch) < min_count:
            min_count = text.count(ch)
            least_char = ch

    print("Least frequent character:", least_char)

#Input string
text = "statistics"

#Function call
least_frequent_char(text)