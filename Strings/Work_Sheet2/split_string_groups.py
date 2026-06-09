
"""
Split String into Groups of n Characters
Explanation: Divide a string into equal-sized chunks.
Input: "abcdefgh", n = 3
Expected Output: ['abc', 'def', 'gh']
"""
#Function to split string into groups of n characters
def split_groups(text, n):
    groups = []

    for i in range(0, len(text), n):
        groups.append(text[i:i+n])

    print(groups)

#Input
text = "abcdefgh"
n = 3

#Function call
split_groups(text, n)