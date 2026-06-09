
"""
Filter Strings with a Combination of k Substrings
Explanation: From a list, select only the strings that contain all of a set of k substrings.
Input: List = ["applebanana", "apple", "banana", "applebananacherry"], Substrings = ["apple", "banana"]
Expected Output: ["applebanana", "applebananacherry"]
"""
#Function to filter strings containing all substrings
def filter_strings(strings, substrings):
    result = []

    for s in strings:
        if all(sub in s for sub in substrings):
            result.append(s)

    print(result)

#Input
strings = ["applebanana", "apple", "banana", "applebananacherry"]
substrings = ["apple", "banana"]

#Function call
filter_strings(strings, substrings)