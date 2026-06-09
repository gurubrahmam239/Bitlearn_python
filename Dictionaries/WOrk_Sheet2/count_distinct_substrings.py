
"""
38. Count Distinct Substrings (Rabin-Karp)
Count all distinct substrings of a string using Rabin-Karp algorithm and a dictionary.
Input: s = "abc"
Expected Output: 6
"""

#Count distinct substrings
def count_substrings():
    s = "abc"
    substrings = {}
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            substrings[s[i:j]] = 1
    print(len(substrings))
count_substrings()