
"""
Generate All Permutations of a String
Explanation: List all possible ways to rearrange the characters.
Input: "abc"
Expected Output: ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']
"""

from itertools import permutations

#Function to generate all permutations
def generate_permutations(text):
    result = [''.join(p) for p in permutations(text)]
    print(result)

#Input string
text = "abc"

#Function call
generate_permutations(text)