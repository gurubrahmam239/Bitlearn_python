
"""
Reverse Sort a String
Explanation: Sort the characters of the string in descending order.
Input: "python"
Expected Output: "ytponh"
"""
#Function to reverse sort a string
def reverse_sort(text):
    result = ''.join(sorted(text, reverse=True))
    print(result)

#Input string
text = "python"

#Function call
reverse_sort(text)