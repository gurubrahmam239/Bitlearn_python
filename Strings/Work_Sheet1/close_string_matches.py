
"""
Find Close Matches for a String in a List
Explanation: Find list entries that are similar to the given word
 (helpful for typo correction).
Input: Target = "apple", List = ["apply", "apples", "ape", "maple"]
Expected Output: Close matches: ['apply', 'apples']
"""
from difflib import get_close_matches

#Function to find close matches
def find_matches(target, words):
    matches = get_close_matches(target, words)
    print("Close matches:", matches)

#Input
target = "apple"
words = ["apply", "apples", "ape", "maple"]

#Function call
find_matches(target, words)