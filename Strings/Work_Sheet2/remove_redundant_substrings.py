
"""
Remove Redundant Substrings from a List
Explanation: From a list of strings, remove repeated substring patterns.
Input: ["hellohello", "world", "testtesttest"]
Expected Output: ["hello", "world", "test"]
"""
#Function to remove redundant substrings
def remove_redundant(strings):
    result = []

    for s in strings:
        for i in range(1, len(s) + 1):
            part = s[:i]

            if part * (len(s) // len(part)) == s:
                result.append(part)
                break

    print(result)

#Input list
strings = ["hellohello", "world", "testtesttest"]

#Function call
remove_redundant(strings)